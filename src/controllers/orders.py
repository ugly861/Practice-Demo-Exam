from datetime import date
from typing import Optional

import sqlite3
from fastapi import APIRouter, Header, HTTPException
from pydantic import BaseModel

from db import get_connection
from .auth import Role, require_role

router = APIRouter(prefix="/api/orders", tags=["orders"])

class OrderRequest(BaseModel):
    order_number: Optional[int] = None
    order_date: date
    delivery_date: date
    dp_id: int
    status_id: int


class NewOrder(OrderRequest):
    client_id: int
    article: str
    amount: int

@router.get("/lookups")
async def get_order_lookups(token: str = Header(None)):
    require_role(token, [Role.Administrator.value, Role.Manager.value])
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("SELECT id, name FROM status ORDER BY name")
        statuses = cur.fetchall()
        cur.execute("SELECT id, address FROM delivery_points ORDER BY address")
        dps = cur.fetchall()
        return {"statuses": [dict(r) for r in statuses], "delivery_points": [dict(r) for r in dps], "is_id": True,
                "clients": [dict(r) for r in conn.execute("SELECT id, surname || ' ' || name AS name FROM users WHERE role_id=3 ORDER BY surname")],
                "products": [dict(r) for r in conn.execute("SELECT article, name, amount FROM products ORDER BY article")]}
    finally:
        conn.close()

@router.get("/")
async def get_orders(token: str = Header(None)):
    require_role(token, [Role.Administrator.value, Role.Manager.value])
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("""
            SELECT o.order_number, o.order_date, o.delivery_date, o.dp_id,
                   dp.address AS delivery_address, o.status_id, s.name AS status,
                   (SELECT group_concat(article || ' × ' || amount, ', ') FROM order_items i WHERE i.order_number=o.order_number) AS items
            FROM orders o
            JOIN status s ON s.id = o.status_id
            LEFT JOIN delivery_points dp ON dp.id = o.dp_id
            ORDER BY o.order_date DESC, o.order_number DESC
        """)
        return [dict(r) for r in cur.fetchall()]
    finally:
        conn.close()

@router.get("/{order_number}")
async def get_order(order_number: int, token: str = Header(None)):
    require_role(token, [Role.Administrator.value])
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("SELECT order_number, order_date, delivery_date, dp_id, status_id FROM orders WHERE order_number = ?", (order_number,))
        row = cur.fetchone()
        if not row:
            raise HTTPException(404, "Заказ не найден.")
        return dict(row)
    finally:
        conn.close()

@router.post("/", status_code=201)
async def create_order(body: NewOrder, token: str = Header(None)):
    require_role(token, [Role.Administrator.value])
    if body.delivery_date and body.delivery_date < body.order_date:
        raise HTTPException(400, "Дата доставки не может быть раньше даты заказа.")
    conn = get_connection()
    try:
        cur = conn.cursor()
        if not cur.execute("SELECT id FROM users WHERE id=? AND role_id=3", (body.client_id,)).fetchone():
            raise HTTPException(400, "Выберите клиента из списка.")
        if body.amount < 1 or body.amount > 999999:
            raise HTTPException(400, "Введите целое количество от 1 до 999999.")
        cur.execute("""
            INSERT INTO orders (order_date, delivery_date, dp_id, status_id, client_id, code)
            VALUES (?, ?, ?, ?, ?, (SELECT COALESCE(MAX(code), 800) + 1 FROM orders))
        """, (body.order_date.isoformat(), body.delivery_date.isoformat(), body.dp_id, body.status_id, body.client_id))
        num = cur.lastrowid
        cur.execute("INSERT INTO order_items (order_number, article, amount) VALUES (?, ?, ?)",
                    (num, body.article, body.amount))
        conn.commit()
        return {"order_number": num}
    except sqlite3.IntegrityError:
        conn.rollback()
        raise HTTPException(400, "Не удалось создать заказ. Проверьте номер, статус и пункт выдачи.")
    finally:
        conn.close()

@router.put("/{order_number}")
async def update_order(order_number: int, body: OrderRequest, token: str = Header(None)):
    require_role(token, [Role.Administrator.value])
    if body.delivery_date and body.delivery_date < body.order_date:
        raise HTTPException(400, "Дата доставки не может быть раньше даты заказа.")
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("""
            UPDATE orders SET order_date=?, delivery_date=?, dp_id=?, status_id=?
            WHERE order_number = ?
        """, (body.order_date.isoformat(), body.delivery_date.isoformat(), body.dp_id, body.status_id, order_number))
        if cur.rowcount == 0:
            raise HTTPException(404, "Заказ не найден.")
        conn.commit()
        return {"order_number": order_number}
    except sqlite3.IntegrityError:
        conn.rollback()
        raise HTTPException(400, "Проверьте статус и пункт выдачи.")
    finally:
        conn.close()

@router.delete("/{order_number}")
async def delete_order(order_number: int, token: str = Header(None)):
    require_role(token, [Role.Administrator.value])
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("DELETE FROM order_items WHERE order_number = ?", (order_number,))
        cur.execute("DELETE FROM orders WHERE order_number = ?", (order_number,))
        if cur.rowcount == 0:
            conn.rollback()
            raise HTTPException(404, "Заказ не найден.")
        conn.commit()
        return {"deleted": True}
    finally:
        conn.close()
