DROP DATABASE IF EXISTS day4_v1;
CREATE DATABASE day4_v1 CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE day4_v1;

CREATE TABLE roles (
    role_id INT PRIMARY KEY AUTO_INCREMENT,
    role_name VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE users (
    user_id INT PRIMARY KEY AUTO_INCREMENT,
    full_name VARCHAR(100) NOT NULL,
    username VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(50) NOT NULL,
    role_id INT NOT NULL,
    FOREIGN KEY (role_id) REFERENCES roles(role_id)
);

CREATE TABLE categories (
    category_id INT PRIMARY KEY AUTO_INCREMENT,
    category_name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE products (
    product_id INT PRIMARY KEY AUTO_INCREMENT,
    product_name VARCHAR(100) NOT NULL,
    description TEXT,
    price DECIMAL(10, 2) NOT NULL,
    image VARCHAR(100),
    category_id INT NOT NULL,
    FOREIGN KEY (category_id) REFERENCES categories(category_id)
);

CREATE TABLE destinations (
    destination_id INT PRIMARY KEY AUTO_INCREMENT,
    destination_name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE statuses (
    status_id INT PRIMARY KEY AUTO_INCREMENT,
    status_name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE orders (
    order_id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    destination_id INT NOT NULL,
    delivery_place VARCHAR(200) NOT NULL,
    total_amount DECIMAL(10, 2) NOT NULL,
    status_id INT NOT NULL DEFAULT 1,
    order_date DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id),
    FOREIGN KEY (destination_id) REFERENCES destinations(destination_id),
    FOREIGN KEY (status_id) REFERENCES statuses(status_id)
);

CREATE TABLE order_items (
    order_item_id INT PRIMARY KEY AUTO_INCREMENT,
    order_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    unit_price DECIMAL(10, 2) NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders(order_id) ON DELETE CASCADE,
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

INSERT INTO roles(role_name) VALUES
('client'),
('manager'),
('admin');

INSERT INTO users(full_name, username, password, role_id) VALUES
('Иван Клиент', 'client', 'client123', 1),
('Петр Клиент', 'client2', 'client123', 1),
('Мария Менеджер', 'manager', 'manager123', 2),
('Анна Администратор', 'admin', 'admin123', 3);

INSERT INTO categories(category_name) VALUES
('Электроника'),
('Канцелярия'),
('Аксессуары');

INSERT INTO products(product_name, description, price, image, category_id) VALUES
('Ноутбук', 'Рабочий ноутбук для учебы и офиса', 55000.00, 'notebook.png', 1),
('Монитор', 'Монитор 24 дюйма', 13500.00, 'monitor.png', 1),
('Клавиатура', 'Проводная клавиатура', 1800.00, 'keyboard.png', 3),
('Мышь', 'Компьютерная мышь', 950.00, 'mouse.png', 3),
('Ручка', 'Синяя шариковая ручка', 50.00, 'pen.png', 2),
('Наушники', 'Проводные наушники', 2100.00, 'headset.png', 3);

INSERT INTO destinations(destination_name) VALUES
('Самовывоз'),
('Доставка');

INSERT INTO statuses(status_name) VALUES
('Новый'),
('В работе'),
('Готов'),
('Выдан'),
('Отменен');

INSERT INTO orders(user_id, destination_id, delivery_place, total_amount, status_id) VALUES
(1, 1, 'Пункт выдачи №1', 950.00, 1),
(1, 2, 'Москва, ул. Примерная, 10', 100.00, 2),
(2, 1, 'Пункт выдачи №2', 13500.00, 3);

INSERT INTO order_items(order_id, product_id, quantity, unit_price) VALUES
(1, 4, 1, 950.00),
(2, 5, 2, 50.00),
(3, 2, 1, 13500.00);
