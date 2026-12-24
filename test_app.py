import tempfile
import unittest
from pathlib import Path

from fastapi.testclient import TestClient
import db
from main import app


class StoreTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.old_db = db.DATABASE
        db.DATABASE = Path(cls.temp.name) / 'test.db'
        cls.password = db.init_db(demo=True)
        cls.api = TestClient(app)

    @classmethod
    def tearDownClass(cls):
        cls.api.close()
        db.DATABASE = cls.old_db
        cls.temp.cleanup()

    def login(self, name):
        response = self.api.post('/api/auth/', json={'login': name, 'password': self.password})
        self.assertEqual(response.status_code, 200)
        self.assertNotIn('password_hash', response.json())
        return {'token': response.json()['token']}

    def test_guest(self):
        self.assertEqual(len(self.api.get('/api/products/').json()), 30)
        self.assertEqual(self.api.get('/api/orders/').status_code, 401)

    def test_client(self):
        headers = self.login('client')
        self.assertEqual(self.api.get('/api/orders/', headers=headers).status_code, 403)

    def test_manager(self):
        h = self.login('manager')
        rows = self.api.get('/api/products/?field=amount&order=desc', headers=h).json()
        amounts = [row['amount'] for row in rows]
        self.assertEqual(amounts, sorted(amounts, reverse=True))
        self.assertEqual(len(self.api.get('/api/orders/', headers=h).json()), 15)
        self.assertEqual(self.api.delete('/api/orders/101', headers=h).status_code, 403)

    def test_logout(self):
        h = self.login('admin')
        self.api.post('/api/auth/logout', headers=h)
        self.assertEqual(self.api.get('/api/orders/', headers=h).status_code, 401)

    def test_wrong_password(self):
        r = self.api.post('/api/auth/', json={'login':'admin', 'password':''})
        self.assertEqual(r.status_code, 401)

    def test_admin(self):
        h = self.login('admin')
        product = dict(name='Туфли', article='TEST1', unit_id=1, category_id=1,
                       producer_id=1, supplier_id=1, amount=3, price=3500, discount=5)
        url = '/api/products/'
        self.assertEqual(self.api.post(url, data=product, headers=h).status_code, 201)
        self.assertEqual(self.api.post(url, data=product, headers=h).status_code, 400)
        url += product.pop('article')
        product['price'] = -1
        self.assertEqual(self.api.put(url, data=product, headers=h).status_code, 400)
        product['price'] = 3400
        self.assertEqual(self.api.put(url, data=product, headers=h).status_code, 200)
        self.assertEqual(self.api.get(url, headers=h).json()['price'], 3400)
        order = dict(order_date='2026-12-22', delivery_date='2026-12-21', dp_id=1,
                     status_id=1, client_id=7, article='TEST1', amount=2)
        orders = '/api/orders/'
        self.assertEqual(self.api.post(orders, json=order, headers=h).status_code, 400)
        order['delivery_date'] = '2026-12-25'
        r = self.api.post(orders, json=order, headers=h)
        self.assertEqual(r.status_code, 201, r.text)
        self.assertEqual(self.api.delete(url, headers=h).status_code, 400)
        orders += str(r.json()['order_number'])
        order['status_id'] = 2
        self.assertEqual(self.api.put(orders, json=order, headers=h).status_code, 200)
        self.assertEqual(self.api.get(orders, headers=h).json()['status_id'], 2)
        self.assertEqual(self.api.delete(orders, headers=h).status_code, 200)
        self.assertEqual(self.api.delete(url, headers=h).status_code, 200)
        self.assertEqual(self.api.get(url, headers=h).status_code, 404)
