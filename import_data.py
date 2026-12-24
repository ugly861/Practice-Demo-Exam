"""Создаёт скрипт импорта из нормализованной книги варианта 2."""
import sqlite3
from datetime import datetime
from pathlib import Path

from openpyxl import load_workbook
from werkzeug.security import generate_password_hash

ROOT = Path(__file__).resolve().parent
book = load_workbook(ROOT / 'data/user_import.xlsx', data_only=True)
db = sqlite3.connect(':memory:')
db.executescript((ROOT / 'schema.sql').read_text(encoding='utf-8'))


def clean(value):
    if isinstance(value, str):
        return value.strip()
    if isinstance(value, datetime):
        return value.date().isoformat()
    return value


# Сначала справочники, затем записи с внешними ключами.
tables = ['roles', 'units', 'producer', 'category', 'supplier', 'status',
          'delivery_points', 'users', 'products', 'orders', 'order_items']
for table in tables:
    count = len(db.execute(f'PRAGMA table_info({table})').fetchall())
    marks = ', '.join('?' for _ in range(count))
    for row in book[table].iter_rows(min_row=2, max_col=count, values_only=True):
        if row[0] is None:
            continue
        values = [clean(v) for v in row]
        if table == 'users':
            values[-1] = generate_password_hash(values[-1], method='pbkdf2:sha256:600000')
        db.execute(f'INSERT INTO {table} VALUES ({marks})', values)
    print(table, db.execute(f'SELECT COUNT(*) FROM {table}').fetchone()[0])

assert not db.execute('PRAGMA foreign_key_check').fetchall()
sql = '\n'.join(db.iterdump())
(ROOT / 'data/private.sql').write_text('PRAGMA foreign_keys=OFF;\n' + sql + '\nPRAGMA foreign_keys=ON;\n', encoding='utf-8')
