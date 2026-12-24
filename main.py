import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from db import ROOT, init_db
from src.controllers.products import router as products_router, IMG_DIR
from src.controllers.auth import router as auth_router
from src.controllers.orders import router as orders_router

app = FastAPI(title="ООО «Обувь»", version="1.0")
web = ROOT / 'frontend/dist'
app.mount("/api/images", StaticFiles(directory=IMG_DIR), name="images")
app.mount("/assets", StaticFiles(directory=web / 'assets', check_dir=False), name="assets")
app.include_router(products_router)
app.include_router(auth_router)
app.include_router(orders_router)


@app.exception_handler(RequestValidationError)
async def input_error(request, error):
    return JSONResponse(status_code=422, content={'detail': 'Проверьте даты, числа и обязательные поля.'})


@app.get('/api/')
def info():
    return {'message': 'Каталог товаров и заказы ООО «Обувь»'}


@app.get('/icon.png', include_in_schema=False)
def icon():
    return FileResponse(web / 'icon.png')


@app.get('/{page:path}', include_in_schema=False)
def frontend(page: str):
    if page.startswith('api/'):
        raise HTTPException(404, 'Запись не найдена')
    return FileResponse(web / 'index.html')


if __name__ == '__main__':
    init_db()
    uvicorn.run(app, host='127.0.0.1', port=8002)
