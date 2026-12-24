import secrets
from werkzeug.security import generate_password_hash
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATABASE = ROOT / 'store.db'


def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    conn.execute('PRAGMA foreign_keys = ON')
    return conn


def init_db(demo=False):
    conn = get_connection()
    try:
        if not conn.execute("SELECT 1 FROM sqlite_master WHERE name='products'").fetchone():
            source = ROOT / 'data/private.sql'
            if demo or not source.exists():
                source = ROOT / 'database.sql'
            conn.executescript(source.read_text(encoding='utf-8'))
        if conn.execute("SELECT 1 FROM users WHERE password_hash=''").fetchone():
            password = secrets.token_urlsafe(12)
            hashed = generate_password_hash(password, method='pbkdf2:sha256:600000')
            conn.execute("UPDATE users SET password_hash=? WHERE password_hash=''", (hashed,))
            if not demo:
                (ROOT / '.demo-password').write_text(password, encoding='utf-8')
                print('Пароль для admin, manager и client сохранён в .demo-password')
            conn.commit()
            return password
    finally:
        conn.close()
