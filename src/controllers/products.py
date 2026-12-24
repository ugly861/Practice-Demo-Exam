import io
import os
import uuid
from pathlib import Path
from typing import Literal, Optional

import sqlite3
from fastapi import APIRouter, File, Form, Header, HTTPException, Query, UploadFile
from PIL import Image

from db import ROOT, get_connection
from .auth import Role, check_token, require_role

router = APIRouter(prefix="/api/products", tags=["products"])
IMG_DIR = ROOT / "src/static/images"
IMG_DIR.mkdir(parents=True, exist_ok=True)

SELECT_SQL = """
    SELECT p.id, p.article, p.image, p.name, p.category_id, category.name AS category,
           p.price, p.description, p.producer_id, producer.name AS producer,
           p.supplier_id, supplier.name AS supplier, p.unit_id, units.value AS unit,
           p.amount, p.discount
    FROM products p
    JOIN units ON units.id = p.unit_id
    JOIN supplier ON supplier.id = p.supplier_id
    JOIN producer ON producer.id = p.producer_id
    JOIN category ON category.id = p.category_id
"""

@router.get("/lookups")
async def get_lookups(token: str = Header(None)):
    require_role(token, [Role.Administrator.value, Role.Manager.value])
    conn = get_connection()
    try:
        cur = conn.cursor()
        res = {}
        for key, sql in [
            ("categories", "SELECT id, name FROM category ORDER BY name"),
            ("producers", "SELECT id, name FROM producer ORDER BY name"),
            ("suppliers", "SELECT id, name FROM supplier ORDER BY name"),
            ("units", "SELECT id, value AS name FROM units ORDER BY value"),
        ]:
            cur.execute(sql)
            res[key] = [dict(r) for r in cur.fetchall()]
        return res
    finally:
        conn.close()

@router.get("/")
async def get_products(
    field: Literal["name", "price", "amount"] = Query("name"),
    order: Literal["asc", "desc"] = Query("asc"),
    token: str = Header(None)
):
    user = check_token(token)
    if not user or user["role_id"] == Role.AuthUser.value:
        return get_data("name", "asc")
    return get_data(field, order)

@router.get("/{article}")
async def get_product(article: str, token: str = Header(None)):
    require_role(token, [Role.Administrator.value])
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(f"{SELECT_SQL} WHERE p.article = ?", (article,))
        row = cur.fetchone()
        if not row:
            raise HTTPException(404, "Товар не найден.")
        return dict(row)
    finally:
        conn.close()

@router.post("/", status_code=201)
async def create_product(
    article: str = Form(...), name: str = Form(...), category_id: int = Form(...),
    description: str = Form(""), producer_id: int = Form(...), supplier_id: int = Form(...),
    price: float = Form(...), unit_id: int = Form(...), amount: int = Form(...),
    discount: int = Form(0), image: Optional[UploadFile] = File(None), token: str = Header(None)
):
    require_role(token, [Role.Administrator.value])
    article, name, description = article.strip(), name.strip(), description.strip()
    if not article or len(article) > 50 or "/" in article or article.lower() in ("new", "lookups", ".", ".."):
        raise HTTPException(400, "Укажите артикул (до 50 символов, без '/').")
    validate_product(name, description, price, amount, discount)

    new_image = await save_image(image) if image and image.filename else None
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("SELECT article FROM products WHERE article = ?", (article,))
        if cur.fetchone():
            delete_image(new_image)
            raise HTTPException(400, "Товар с таким артикулом уже существует.")
        cur.execute("""
            INSERT INTO products (article, name, unit_id, price, supplier_id, producer_id,
                                  category_id, discount, amount, description, image)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (article, name, unit_id, round(price, 2), supplier_id, producer_id,
              category_id, discount, amount, description, new_image))
        conn.commit()
        return {"article": article, "image": new_image}
    except sqlite3.IntegrityError:
        conn.rollback()
        delete_image(new_image)
        raise HTTPException(400, "Проверьте выбранные справочники.")
    except HTTPException:
        raise
    except Exception:
        conn.rollback()
        delete_image(new_image)
        raise
    finally:
        conn.close()

@router.put("/{article}")
async def update_product(
    article: str, name: str = Form(...), category_id: int = Form(...),
    description: str = Form(""), producer_id: int = Form(...), supplier_id: int = Form(...),
    price: float = Form(...), unit_id: int = Form(...), amount: int = Form(...),
    discount: int = Form(0), image: Optional[UploadFile] = File(None), token: str = Header(None)
):
    require_role(token, [Role.Administrator.value])
    name, description = name.strip(), description.strip()
    validate_product(name, description, price, amount, discount)

    new_image = await save_image(image) if image and image.filename else None
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("SELECT image FROM products WHERE article = ?", (article,))
        old = cur.fetchone()
        if not old:
            delete_image(new_image)
            raise HTTPException(404, "Товар не найден.")
        image_name = new_image if new_image else old["image"]
        cur.execute("""
            UPDATE products SET name=?, unit_id=?, price=?, supplier_id=?, producer_id=?,
                category_id=?, discount=?, amount=?, description=?, image=?
            WHERE article = ?
        """, (name, unit_id, round(price, 2), supplier_id, producer_id, category_id,
              discount, amount, description, image_name, article))
        conn.commit()
        if new_image:
            delete_image(old["image"])
        return {"article": article, "image": image_name}
    except sqlite3.IntegrityError:
        conn.rollback()
        delete_image(new_image)
        raise HTTPException(400, "Проверьте выбранные справочники.")
    except HTTPException:
        raise
    except Exception:
        conn.rollback()
        delete_image(new_image)
        raise
    finally:
        conn.close()

@router.delete("/{article}")
async def delete_product(article: str, token: str = Header(None)):
    require_role(token, [Role.Administrator.value])
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("SELECT image FROM products WHERE article = ?", (article,))
        row = cur.fetchone()
        if not row:
            raise HTTPException(404, "Товар не найден.")
        cur.execute("SELECT COUNT(*) AS cnt FROM order_items WHERE article = ?", (article,))
        if cur.fetchone()["cnt"] > 0:
            raise HTTPException(400, "Нельзя удалить товар: он присутствует в заказе.")
        cur.execute("DELETE FROM products WHERE article = ?", (article,))
        conn.commit()
        delete_image(row["image"])
        return {"deleted": True}
    finally:
        conn.close()

def get_data(field: str, order: str):
    col = {"name": "p.name", "price": "p.price", "amount": "p.amount"}[field]
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(f"{SELECT_SQL} ORDER BY {col} {order.upper()}")
        products = [dict(r) for r in cur.fetchall()]
        for product in products:
            if product["image"] and not (IMG_DIR / product["image"]).is_file():
                product["image"] = None
        return products
    finally:
        conn.close()

def validate_product(name: str, desc: str, price: float, amount: int, discount: int):
    if not name or len(name) > 50 or len(desc) > 100:
        raise HTTPException(400, "Наименование до 50 символов (обязательно), описание до 100.")
    if not 0 <= price <= 999999999 or round(price, 2) != price or not (0 <= amount <= 255) or not (0 <= discount <= 100):
        raise HTTPException(400, "Цена от 0 до 999999999 с точностью до копейки, количество 0–255, скидка 0–100%.")

async def save_image(file: UploadFile) -> str:
    ext = Path(file.filename or "").suffix.lower()
    if ext not in {".jpg", ".jpeg", ".png", ".webp", ".gif"}:
        raise HTTPException(400, "Загрузите изображение JPG, PNG, WEBP или GIF.")
    try:
        img = Image.open(io.BytesIO(await file.read()))
        img.load()
    except Exception:
        raise HTTPException(400, "Не удалось прочитать файл как изображение.")
    img.thumbnail((300, 200))
    if ext in {".jpg", ".jpeg"} and img.mode != "RGB":
        img = img.convert("RGB")
    file_name = f"{uuid.uuid4().hex}{ext}"
    img.save(IMG_DIR / file_name)
    return file_name

def delete_image(name: Optional[str]):
    if not name or len(Path(name).stem) != 32:
        return
    p = IMG_DIR / os.path.basename(name)
    if p.is_file():
        p.unlink()
