import secrets
from enum import IntEnum
from time import time
from typing import Optional

from fastapi import APIRouter, HTTPException, Header
from pydantic import BaseModel
from werkzeug.security import check_password_hash

from db import get_connection


class Role(IntEnum):
    Administrator = 1
    Manager = 2
    AuthUser = 3


class LoginRequest(BaseModel):
    login: str
    password: str


router = APIRouter(prefix="/api/auth", tags=["auth"])
sessions = {}


@router.post("/")
def login(body: LoginRequest):
    conn = get_connection()
    try:
        row = conn.execute('SELECT * FROM users WHERE login=?', (body.login.strip(),)).fetchone()
        if not row or not check_password_hash(row['password_hash'], body.password):
            raise HTTPException(401, "Неверный логин или пароль. Проверьте раскладку и повторите ввод.")
        user = dict(row)
        del user['password_hash']
        token = secrets.token_urlsafe(32)
        sessions[token] = (user, time() + 3600)
        return dict(user, token=token, role=user['role_id'])
    finally:
        conn.close()


@router.post('/logout')
def logout(token: Optional[str] = Header(None)):
    sessions.pop(token, None)
    return {'ok': True}


def check_token(token):
    user, expires = sessions.get(token, (None, 0))
    if expires < time():
        sessions.pop(token, None)
        return None
    return user


def require_role(token, roles):
    user = check_token(token)
    if not user:
        raise HTTPException(401, "Сеанс завершён. Войдите заново.")
    if user['role_id'] not in roles:
        raise HTTPException(403, "Недостаточно прав для этого действия.")
    return user
