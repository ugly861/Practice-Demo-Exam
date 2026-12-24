PRAGMA foreign_keys = ON;

CREATE TABLE roles (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
CREATE TABLE category (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
CREATE TABLE producer (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
CREATE TABLE supplier (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
CREATE TABLE units (id INTEGER PRIMARY KEY, value TEXT NOT NULL UNIQUE);
CREATE TABLE status (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
CREATE TABLE delivery_points (id INTEGER PRIMARY KEY, address TEXT NOT NULL UNIQUE);

CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    role_id INTEGER NOT NULL REFERENCES roles(id),
    surname TEXT NOT NULL,
    name TEXT NOT NULL,
    patronymic TEXT,
    login TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL
);

CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    article TEXT NOT NULL UNIQUE,
    name TEXT NOT NULL,
    unit_id INTEGER NOT NULL REFERENCES units(id),
    price NUMERIC NOT NULL CHECK (price >= 0),
    supplier_id INTEGER NOT NULL REFERENCES supplier(id),
    producer_id INTEGER NOT NULL REFERENCES producer(id),
    category_id INTEGER NOT NULL REFERENCES category(id),
    discount INTEGER NOT NULL CHECK (discount BETWEEN 0 AND 100),
    amount INTEGER NOT NULL CHECK (amount >= 0),
    description TEXT NOT NULL,
    image TEXT
);

CREATE TABLE orders (
    order_number INTEGER PRIMARY KEY,
    order_date TEXT NOT NULL,
    delivery_date TEXT NOT NULL CHECK (delivery_date >= order_date),
    dp_id INTEGER NOT NULL REFERENCES delivery_points(id),
    client_id INTEGER NOT NULL REFERENCES users(id),
    code INTEGER NOT NULL,
    status_id INTEGER NOT NULL REFERENCES status(id)
);

CREATE TABLE order_items (
    id INTEGER PRIMARY KEY,
    order_number INTEGER NOT NULL REFERENCES orders(order_number) ON DELETE CASCADE,
    article TEXT NOT NULL REFERENCES products(article) ON DELETE RESTRICT,
    amount INTEGER NOT NULL CHECK (amount > 0),
    UNIQUE (order_number, article)
);
