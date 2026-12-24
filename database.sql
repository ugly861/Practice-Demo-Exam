PRAGMA foreign_keys=OFF;
BEGIN TRANSACTION;
CREATE TABLE category (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
INSERT INTO "category" VALUES(1,'Мужская обувь');
INSERT INTO "category" VALUES(2,'Женская обувь');
CREATE TABLE delivery_points (id INTEGER PRIMARY KEY, address TEXT NOT NULL UNIQUE);
INSERT INTO "delivery_points" VALUES(1,'Пункт выдачи № 1');
INSERT INTO "delivery_points" VALUES(2,'Пункт выдачи № 2');
INSERT INTO "delivery_points" VALUES(3,'Пункт выдачи № 3');
INSERT INTO "delivery_points" VALUES(4,'Пункт выдачи № 4');
INSERT INTO "delivery_points" VALUES(5,'Пункт выдачи № 5');
INSERT INTO "delivery_points" VALUES(6,'Пункт выдачи № 6');
INSERT INTO "delivery_points" VALUES(7,'Пункт выдачи № 7');
INSERT INTO "delivery_points" VALUES(8,'Пункт выдачи № 8');
INSERT INTO "delivery_points" VALUES(9,'Пункт выдачи № 9');
INSERT INTO "delivery_points" VALUES(10,'Пункт выдачи № 10');
INSERT INTO "delivery_points" VALUES(11,'Пункт выдачи № 11');
INSERT INTO "delivery_points" VALUES(12,'Пункт выдачи № 12');
INSERT INTO "delivery_points" VALUES(13,'Пункт выдачи № 13');
INSERT INTO "delivery_points" VALUES(14,'Пункт выдачи № 14');
INSERT INTO "delivery_points" VALUES(15,'Пункт выдачи № 15');
INSERT INTO "delivery_points" VALUES(16,'Пункт выдачи № 16');
INSERT INTO "delivery_points" VALUES(17,'Пункт выдачи № 17');
INSERT INTO "delivery_points" VALUES(18,'Пункт выдачи № 18');
INSERT INTO "delivery_points" VALUES(19,'Пункт выдачи № 19');
INSERT INTO "delivery_points" VALUES(20,'Пункт выдачи № 20');
INSERT INTO "delivery_points" VALUES(21,'Пункт выдачи № 21');
INSERT INTO "delivery_points" VALUES(22,'Пункт выдачи № 22');
INSERT INTO "delivery_points" VALUES(23,'Пункт выдачи № 23');
INSERT INTO "delivery_points" VALUES(24,'Пункт выдачи № 24');
INSERT INTO "delivery_points" VALUES(25,'Пункт выдачи № 25');
INSERT INTO "delivery_points" VALUES(26,'Пункт выдачи № 26');
INSERT INTO "delivery_points" VALUES(27,'Пункт выдачи № 27');
INSERT INTO "delivery_points" VALUES(28,'Пункт выдачи № 28');
INSERT INTO "delivery_points" VALUES(29,'Пункт выдачи № 29');
INSERT INTO "delivery_points" VALUES(30,'Пункт выдачи № 30');
INSERT INTO "delivery_points" VALUES(31,'Пункт выдачи № 31');
INSERT INTO "delivery_points" VALUES(32,'Пункт выдачи № 32');
INSERT INTO "delivery_points" VALUES(33,'Пункт выдачи № 33');
INSERT INTO "delivery_points" VALUES(34,'Пункт выдачи № 34');
INSERT INTO "delivery_points" VALUES(35,'Пункт выдачи № 35');
INSERT INTO "delivery_points" VALUES(36,'Пункт выдачи № 36');
INSERT INTO "delivery_points" VALUES(37,'Пункт выдачи № 37');
INSERT INTO "delivery_points" VALUES(38,'Пункт выдачи № 38');
INSERT INTO "delivery_points" VALUES(39,'Пункт выдачи № 39');
INSERT INTO "delivery_points" VALUES(40,'Пункт выдачи № 40');
CREATE TABLE order_items (
    id INTEGER PRIMARY KEY,
    order_number INTEGER NOT NULL REFERENCES orders(order_number) ON DELETE CASCADE,
    article TEXT NOT NULL REFERENCES products(article) ON DELETE RESTRICT,
    amount INTEGER NOT NULL CHECK (amount > 0),
    UNIQUE (order_number, article)
);
INSERT INTO "order_items" VALUES(1,101,'B789R2',2);
INSERT INTO "order_items" VALUES(2,102,'J982T3',3);
INSERT INTO "order_items" VALUES(3,103,'K671N4',1);
INSERT INTO "order_items" VALUES(4,104,'F567T2',5);
INSERT INTO "order_items" VALUES(5,105,'L342U7',2);
INSERT INTO "order_items" VALUES(6,106,'P432O9',3);
INSERT INTO "order_items" VALUES(7,107,'S321F4',1);
INSERT INTO "order_items" VALUES(8,108,'U456H7',2);
INSERT INTO "order_items" VALUES(9,109,'W234K8',1);
INSERT INTO "order_items" VALUES(10,110,'Y890M4',3);
INSERT INTO "order_items" VALUES(11,111,'A456P0',1);
INSERT INTO "order_items" VALUES(12,112,'C234T6',2);
INSERT INTO "order_items" VALUES(13,113,'E890V2',3);
INSERT INTO "order_items" VALUES(14,114,'G456X8',2);
INSERT INTO "order_items" VALUES(15,115,'J234Z4',1);
INSERT INTO "order_items" VALUES(16,101,'H341F7',1);
INSERT INTO "order_items" VALUES(17,102,'M452P8',1);
INSERT INTO "order_items" VALUES(18,103,'D234R9',2);
INSERT INTO "order_items" VALUES(19,104,'G789Y5',1);
INSERT INTO "order_items" VALUES(20,105,'N567I8',2);
INSERT INTO "order_items" VALUES(21,106,'R654T0',2);
INSERT INTO "order_items" VALUES(22,107,'T789G2',1);
INSERT INTO "order_items" VALUES(23,108,'V789J3',4);
INSERT INTO "order_items" VALUES(24,109,'X567L1',2);
INSERT INTO "order_items" VALUES(25,110,'Z123N7',2);
INSERT INTO "order_items" VALUES(26,111,'B789R3',2);
INSERT INTO "order_items" VALUES(27,112,'D567U9',1);
INSERT INTO "order_items" VALUES(28,113,'F123W5',1);
INSERT INTO "order_items" VALUES(29,114,'H789Y1',3);
INSERT INTO "order_items" VALUES(30,115,'K567A7',1);
CREATE TABLE orders (
    order_number INTEGER PRIMARY KEY,
    order_date TEXT NOT NULL,
    delivery_date TEXT NOT NULL CHECK (delivery_date >= order_date),
    dp_id INTEGER NOT NULL REFERENCES delivery_points(id),
    client_id INTEGER NOT NULL REFERENCES users(id),
    code INTEGER NOT NULL,
    status_id INTEGER NOT NULL REFERENCES status(id)
);
INSERT INTO "orders" VALUES(101,'2026-12-21','2026-12-23',1,7,9101,1);
INSERT INTO "orders" VALUES(102,'2026-12-22','2026-12-24',3,8,9102,1);
INSERT INTO "orders" VALUES(103,'2026-12-23','2026-12-25',5,9,9103,1);
INSERT INTO "orders" VALUES(104,'2026-12-24','2026-12-26',2,10,9104,1);
INSERT INTO "orders" VALUES(105,'2026-12-25','2026-12-27',7,11,9105,1);
INSERT INTO "orders" VALUES(106,'2026-12-26','2026-12-28',4,12,9106,1);
INSERT INTO "orders" VALUES(107,'2026-12-27','2026-12-29',8,13,9107,1);
INSERT INTO "orders" VALUES(108,'2026-12-28','2026-12-30',6,14,9108,1);
INSERT INTO "orders" VALUES(109,'2026-12-29','2026-12-31',10,15,9109,2);
INSERT INTO "orders" VALUES(110,'2026-12-30','2027-01-01',9,16,9110,2);
INSERT INTO "orders" VALUES(111,'2026-12-31','2027-01-02',12,17,9111,2);
INSERT INTO "orders" VALUES(112,'2027-01-01','2027-01-03',11,18,9112,3);
INSERT INTO "orders" VALUES(113,'2027-01-02','2027-01-04',14,19,9113,3);
INSERT INTO "orders" VALUES(114,'2027-01-03','2027-01-05',13,20,9114,3);
INSERT INTO "orders" VALUES(115,'2027-01-04','2027-01-06',15,7,9115,2);
CREATE TABLE producer (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
INSERT INTO "producer" VALUES(1,'Рос');
INSERT INTO "producer" VALUES(2,'Adidas');
INSERT INTO "producer" VALUES(3,'Alessio Nesca');
INSERT INTO "producer" VALUES(4,'Converse');
INSERT INTO "producer" VALUES(5,'CROSBY');
INSERT INTO "producer" VALUES(6,'Ecco');
INSERT INTO "producer" VALUES(7,'Kari');
INSERT INTO "producer" VALUES(8,'Marco Tozzi');
INSERT INTO "producer" VALUES(9,'Nike');
INSERT INTO "producer" VALUES(10,'Reebok');
INSERT INTO "producer" VALUES(11,'Rieker');
INSERT INTO "producer" VALUES(12,'Salamander');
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
INSERT INTO "products" VALUES(1,'B789R2','Кроссовки',1,5500,1,9,1,5,12,'Мужские кроссовки Nike Air Max, размер 42, цвет черный','101.jpg');
INSERT INTO "products" VALUES(2,'H341F7','Ботинки',1,7200,2,6,1,3,8,'Ботинки мужские Ecco кожаные, размер 43, цвет коричневый',NULL);
INSERT INTO "products" VALUES(3,'J982T3','Туфли',1,4300,3,12,2,7,15,'Туфли женские Salamander, размер 37, цвет бежевый',NULL);
INSERT INTO "products" VALUES(4,'M452P8','Сапоги',1,8900,4,11,2,4,6,'Сапоги женские зимние Rieker, размер 39, цвет черный','104.jpg');
INSERT INTO "products" VALUES(5,'K671N4','Кеды',1,3200,1,4,1,10,20,'Кеды мужские Converse, размер 41, цвет белый','105.jpg');
INSERT INTO "products" VALUES(6,'D234R9','Полуботинки',1,4100,2,8,2,3,9,'Полуботинки женские Marco Tozzi, размер 38, цвет синий','106.jpg');
INSERT INTO "products" VALUES(7,'F567T2','Тапочки',1,800,3,7,1,15,25,'Тапочки домашние мужские, размер 42-43',NULL);
INSERT INTO "products" VALUES(8,'G789Y5','Ботинки',1,6800,4,1,1,2,7,'Ботинки мужские Рос-Обувь, размер 44, цвет черный',NULL);
INSERT INTO "products" VALUES(9,'L342U7','Туфли',1,3900,1,7,2,5,14,'Туфли женские Kari, размер 36, цвет красный','109.jpg');
INSERT INTO "products" VALUES(10,'N567I8','Кроссовки',1,6100,2,2,1,8,11,'Кроссовки мужские Adidas, размер 43, цвет серый','110.jpg');
INSERT INTO "products" VALUES(11,'P432O9','Полуботинки',1,2700,3,3,2,4,10,'Полуботинки женские Alessio Nesca, размер 37, цвет бордовый','111.jpg');
INSERT INTO "products" VALUES(12,'R654T0','Ботинки',1,5200,4,11,2,0,0,'Ботинки женские Rieker, размер 38, цвет черный','112.jpg');
INSERT INTO "products" VALUES(13,'S321F4','Туфли',1,3500,1,5,1,3,9,'Туфли мужские CROSBY, размер 42, цвет коричневый','113.jpg');
INSERT INTO "products" VALUES(14,'T789G2','Сапоги',1,9500,2,6,2,2,5,'Сапоги женские Ecco, размер 37, цвет черный','114.jpg');
INSERT INTO "products" VALUES(15,'U456H7','Кроссовки',1,4800,3,10,1,12,16,'Кроссовки мужские Reebok, размер 44, цвет синий','115.jpg');
INSERT INTO "products" VALUES(16,'V789J3','Тапочки',1,1200,4,7,2,20,18,'Тапочки домашние женские, размер 37-38','116.jpg');
INSERT INTO "products" VALUES(17,'W234K8','Ботинки',1,7100,1,1,2,5,7,'Ботинки женские зимние, размер 39, цвет бежевый','117.jpg');
INSERT INTO "products" VALUES(18,'X567L1','Полуботинки',1,2900,2,8,1,3,12,'Полуботинки мужские Marco Tozzi, размер 41, цвет черный',NULL);
INSERT INTO "products" VALUES(19,'Y890M4','Туфли',1,4200,3,12,2,8,14,'Туфли женские Salamander, размер 38, цвет белый','119.jpg');
INSERT INTO "products" VALUES(20,'Z123N7','Кеды',1,3400,4,4,2,5,19,'Кеды женские Converse, размер 37, цвет розовый','120.jpg');
INSERT INTO "products" VALUES(21,'A456P0','Ботинки',1,6300,1,11,1,4,8,'Ботинки мужские Rieker, размер 43, цвет черный','121.jpg');
INSERT INTO "products" VALUES(22,'B789R3','Кроссовки',1,5900,2,9,2,7,13,'Кроссовки женские Nike, размер 38, цвет белый',NULL);
INSERT INTO "products" VALUES(23,'C234T6','Туфли',1,3800,3,7,1,3,17,'Туфли мужские Kari, размер 42, цвет черный','123.jpg');
INSERT INTO "products" VALUES(24,'D567U9','Сапоги',1,8700,4,1,2,5,6,'Сапоги женские, размер 40, цвет коричневый','124.jpg');
INSERT INTO "products" VALUES(25,'E890V2','Полуботинки',1,3100,1,3,1,4,11,'Полуботинки мужские Alessio Nesca, размер 43, цвет черный','125.jpg');
INSERT INTO "products" VALUES(26,'F123W5','Ботинки',1,7400,2,6,1,2,5,'Ботинки мужские Ecco, размер 42, цвет синий','126.jpg');
INSERT INTO "products" VALUES(27,'G456X8','Кроссовки',1,5300,3,2,2,10,15,'Кроссовки женские Adidas, размер 37, цвет розовый','127.jpg');
INSERT INTO "products" VALUES(28,'H789Y1','Тапочки',1,700,4,7,1,18,22,'Тапочки мужские, размер 44-45','128.jpg');
INSERT INTO "products" VALUES(29,'J234Z4','Туфли',1,4500,1,12,2,6,12,'Туфли женские Salamander, размер 39, цвет черный','129.jpg');
INSERT INTO "products" VALUES(30,'K567A7','Ботинки',1,8200,2,11,2,3,4,'Ботинки женские Rieker, размер 38, цвет бежевый','130.jpg');
CREATE TABLE roles (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
INSERT INTO "roles" VALUES(1,'Администратор');
INSERT INTO "roles" VALUES(2,'Менеджер');
INSERT INTO "roles" VALUES(3,'Авторизованный клиент');
CREATE TABLE status (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
INSERT INTO "status" VALUES(1,'Доставлен');
INSERT INTO "status" VALUES(2,'Новый');
INSERT INTO "status" VALUES(3,'Обработка');
CREATE TABLE supplier (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
INSERT INTO "supplier" VALUES(1,'СпортМастер');
INSERT INTO "supplier" VALUES(2,'ОбувьМаркет');
INSERT INTO "supplier" VALUES(3,'СтильОбувь');
INSERT INTO "supplier" VALUES(4,'ОбувьДляВас');
CREATE TABLE units (id INTEGER PRIMARY KEY, value TEXT NOT NULL UNIQUE);
INSERT INTO "units" VALUES(1,'шт');
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    role_id INTEGER NOT NULL REFERENCES roles(id),
    surname TEXT NOT NULL,
    name TEXT NOT NULL,
    patronymic TEXT,
    login TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL
);
INSERT INTO "users" VALUES(1,1,'Пользователь','1','','admin','');
INSERT INTO "users" VALUES(2,1,'Пользователь','2','','demo2','');
INSERT INTO "users" VALUES(3,1,'Пользователь','3','','demo3','');
INSERT INTO "users" VALUES(4,2,'Пользователь','4','','manager','');
INSERT INTO "users" VALUES(5,2,'Пользователь','5','','demo5','');
INSERT INTO "users" VALUES(6,2,'Пользователь','6','','demo6','');
INSERT INTO "users" VALUES(7,3,'Пользователь','7','','client','');
INSERT INTO "users" VALUES(8,3,'Пользователь','8','','demo8','');
INSERT INTO "users" VALUES(9,3,'Пользователь','9','','demo9','');
INSERT INTO "users" VALUES(10,3,'Пользователь','10','','demo10','');
INSERT INTO "users" VALUES(11,3,'Пользователь','11','','demo11','');
INSERT INTO "users" VALUES(12,3,'Пользователь','12','','demo12','');
INSERT INTO "users" VALUES(13,3,'Пользователь','13','','demo13','');
INSERT INTO "users" VALUES(14,3,'Пользователь','14','','demo14','');
INSERT INTO "users" VALUES(15,3,'Пользователь','15','','demo15','');
INSERT INTO "users" VALUES(16,3,'Пользователь','16','','demo16','');
INSERT INTO "users" VALUES(17,3,'Пользователь','17','','demo17','');
INSERT INTO "users" VALUES(18,3,'Пользователь','18','','demo18','');
INSERT INTO "users" VALUES(19,3,'Пользователь','19','','demo19','');
INSERT INTO "users" VALUES(20,3,'Пользователь','20','','demo20','');
COMMIT;
PRAGMA foreign_keys=ON;
