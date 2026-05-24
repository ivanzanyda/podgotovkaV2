import pymysql
from pymysql import MySQLError


def db_connect():
    try:
        return pymysql.connect(
            host='localhost',
            user='root',
            password='root',
            database='day4_v1',
            cursorclass=pymysql.cursors.DictCursor,
            autocommit=True
        )
    except MySQLError as e:
        print('ошибка подключения к бд',e)

def check_login(username, password):
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("""
SELECT users.user_id, users.full_name, roles.role_name
FROM users
JOIN roles ON roles.role_id = users.role_id
WHERE users.username = %s AND users.password = %s
""", (username, password))
            return cursor.fetchone()
    finally:
        db.close()


def all_categories():
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("SELECT category_id, category_name FROM categories ORDER BY category_name")
            return cursor.fetchall()
    finally:
        db.close()


def all_destinations():
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("SELECT destination_id, destination_name FROM destinations ORDER BY destination_id")
            return cursor.fetchall()
    finally:
        db.close()


def all_statuses():
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("SELECT status_id, status_name FROM statuses ORDER BY status_id")
            return cursor.fetchall()
    finally:
        db.close()


def all_clients():
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("""
SELECT users.user_id, users.full_name
FROM users
JOIN roles ON roles.role_id = users.role_id
WHERE roles.role_name = 'client'
ORDER BY users.full_name
""")
            return cursor.fetchall()
    finally:
        db.close()


def all_products():
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("""
SELECT products.product_id, products.product_name, products.description,
       products.price, products.image, products.category_id, categories.category_name
FROM products
JOIN categories ON categories.category_id = products.category_id
ORDER BY products.product_id
""")
            return cursor.fetchall()
    finally:
        db.close()


def one_product(product_id):
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("""
SELECT products.product_id, products.product_name, products.description,
       products.price, products.image, products.category_id, categories.category_name
FROM products
JOIN categories ON categories.category_id = products.category_id
WHERE products.product_id = %s
""", (product_id,))
            return cursor.fetchone()
    finally:
        db.close()


def products_by_category(category_id):
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("""
SELECT products.product_id, products.product_name, products.description,
       products.price, products.image, products.category_id, categories.category_name
FROM products
JOIN categories ON categories.category_id = products.category_id
WHERE products.category_id = %s
ORDER BY products.product_id
""", (category_id,))
            return cursor.fetchall()
    finally:
        db.close()


def search_products(text):
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("""
SELECT products.product_id, products.product_name, products.description,
       products.price, products.image, products.category_id, categories.category_name
FROM products
JOIN categories ON categories.category_id = products.category_id
WHERE products.product_name LIKE %s
ORDER BY products.product_id
""", (f'%{text}%',))
            return cursor.fetchall()
    finally:
        db.close()


def products_sorted(sort_name, direction):
    db = db_connect()
    try:
        with db.cursor() as cursor:
            if sort_name == 'Цена' and direction == 'ASC':
                cursor.execute("""
SELECT products.product_id, products.product_name, products.description,
       products.price, products.image, products.category_id, categories.category_name
FROM products
JOIN categories ON categories.category_id = products.category_id
ORDER BY products.price ASC
""")
            elif sort_name == 'Цена' and direction == 'DESC':
                cursor.execute("""
SELECT products.product_id, products.product_name, products.description,
       products.price, products.image, products.category_id, categories.category_name
FROM products
JOIN categories ON categories.category_id = products.category_id
ORDER BY products.price DESC
""")
            elif sort_name == 'Название' and direction == 'ASC':
                cursor.execute("""
SELECT products.product_id, products.product_name, products.description,
       products.price, products.image, products.category_id, categories.category_name
FROM products
JOIN categories ON categories.category_id = products.category_id
ORDER BY products.product_name ASC
""")
            elif sort_name == 'Название' and direction == 'DESC':
                cursor.execute("""
SELECT products.product_id, products.product_name, products.description,
       products.price, products.image, products.category_id, categories.category_name
FROM products
JOIN categories ON categories.category_id = products.category_id
ORDER BY products.product_name DESC
""")
            else:
                cursor.execute("""
SELECT products.product_id, products.product_name, products.description,
       products.price, products.image, products.category_id, categories.category_name
FROM products
JOIN categories ON categories.category_id = products.category_id
ORDER BY products.product_id
""")
            return cursor.fetchall()
    finally:
        db.close()


def add_product(product_name, description, price, category_id, image):
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("""
INSERT INTO products(product_name, description, price, category_id, image)
VALUES (%s, %s, %s, %s, %s)
""", (product_name, description, price, category_id, image))
            return True
    except Exception:
        return False
    finally:
        db.close()


def edit_product(product_id, product_name, description, price, category_id, image):
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("""
UPDATE products
SET product_name = %s, description = %s, price = %s, category_id = %s, image = %s
WHERE product_id = %s
""", (product_name, description, price, category_id, image, product_id))
            return True
    except Exception:
        return False
    finally:
        db.close()


def delete_product(product_id):
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("DELETE FROM products WHERE product_id = %s", (product_id,))
            return True
    except Exception:
        return False
    finally:
        db.close()


def all_orders():
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("""
SELECT orders.order_id, orders.order_date, users.user_id, users.full_name AS client_name,
       products.product_id, products.product_name, order_items.quantity,
       destinations.destination_id, destinations.destination_name, orders.delivery_place,
       orders.total_amount, statuses.status_id, statuses.status_name
FROM orders
JOIN users ON users.user_id = orders.user_id
JOIN order_items ON order_items.order_id = orders.order_id
JOIN products ON products.product_id = order_items.product_id
JOIN destinations ON destinations.destination_id = orders.destination_id
JOIN statuses ON statuses.status_id = orders.status_id
ORDER BY orders.order_id DESC
""")
            return cursor.fetchall()
    finally:
        db.close()


def orders_by_user(user_id):
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("""
SELECT orders.order_id, orders.order_date, users.full_name AS client_name,
       products.product_name, order_items.quantity, destinations.destination_name,
       orders.delivery_place, orders.total_amount, statuses.status_name
FROM orders
JOIN users ON users.user_id = orders.user_id
JOIN order_items ON order_items.order_id = orders.order_id
JOIN products ON products.product_id = order_items.product_id
JOIN destinations ON destinations.destination_id = orders.destination_id
JOIN statuses ON statuses.status_id = orders.status_id
WHERE orders.user_id = %s
ORDER BY orders.order_id DESC
""", (user_id,))
            return cursor.fetchall()
    finally:
        db.close()


def one_order(order_id):
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("""
SELECT orders.order_id, users.user_id, products.product_id, order_items.quantity,
       destinations.destination_id, orders.delivery_place, statuses.status_id
FROM orders
JOIN users ON users.user_id = orders.user_id
JOIN order_items ON order_items.order_id = orders.order_id
JOIN products ON products.product_id = order_items.product_id
JOIN destinations ON destinations.destination_id = orders.destination_id
JOIN statuses ON statuses.status_id = orders.status_id
WHERE orders.order_id = %s
""", (order_id,))
            return cursor.fetchone()
    finally:
        db.close()


def add_order(user_id, product_id, quantity, destination_id, delivery_place, status_id=1):
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("SELECT price FROM products WHERE product_id = %s", (product_id,))
            product = cursor.fetchone()
            total = float(product['price']) * int(quantity)
            cursor.execute("""
INSERT INTO orders(user_id, destination_id, delivery_place, total_amount, status_id)
VALUES (%s, %s, %s, %s, %s)
""", (user_id, destination_id, delivery_place, total, status_id))
            order_id = cursor.lastrowid
            cursor.execute("""
INSERT INTO order_items(order_id, product_id, quantity, unit_price)
VALUES (%s, %s, %s, %s)
""", (order_id, product_id, quantity, product['price']))
            return True
    except Exception:
        return False
    finally:
        db.close()


def edit_order(order_id, user_id, product_id, quantity, destination_id, delivery_place, status_id):
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("SELECT price FROM products WHERE product_id = %s", (product_id,))
            product = cursor.fetchone()
            total = float(product['price']) * int(quantity)
            cursor.execute("""
UPDATE orders
SET user_id = %s, destination_id = %s, delivery_place = %s,
    total_amount = %s, status_id = %s
WHERE order_id = %s
""", (user_id, destination_id, delivery_place, total, status_id, order_id))
            cursor.execute("""
UPDATE order_items
SET product_id = %s, quantity = %s, unit_price = %s
WHERE order_id = %s
""", (product_id, quantity, product['price'], order_id))
            return True
    except Exception:
        return False
    finally:
        db.close()


def delete_order(order_id):
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("DELETE FROM orders WHERE order_id = %s", (order_id,))
            return True
    except Exception:
        return False
    finally:
        db.close()


def update_order_status(order_id, status_id):
    db = db_connect()
    try:
        with db.cursor() as cursor:
            cursor.execute("UPDATE orders SET status_id = %s WHERE order_id = %s", (status_id, order_id))
            return True
    except Exception:
        return False
    finally:
        db.close()
