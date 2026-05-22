from PyQt6.QtWidgets import QMainWindow, QTableWidgetItem, QMessageBox
from database.db import (
    all_products, products_by_category, search_products, products_sorted,
    all_categories, all_orders, one_product, one_order,
    delete_product, delete_order
)
from dialogs.product_dialog import product_dialog
from dialogs.admin_order_dialog import admin_order_dialog
from ui.admin_window import Ui_AdminWindow


class admin_window(QMainWindow, Ui_AdminWindow):
    def __init__(self, full_name):
        super().__init__()
        self.setupUi(self)
        self.selected_product_id = None
        self.selected_order_id = None

        self.labelCurrentUser.setText(f'Администратор: {full_name}')

        self.comboBoxCategory.addItem('Все категории', None)
        for row in all_categories():
            self.comboBoxCategory.addItem(row['category_name'], row['category_id'])

        self.comboBoxSort.addItems(['Цена', 'Название'])

        self.tableWidgetProducts.setColumnCount(6)
        self.tableWidgetProducts.setHorizontalHeaderLabels([
            'ID', 'Название', 'Описание', 'Цена', 'Категория', 'Картинка'
        ])
        self.tableWidgetProducts.cellClicked.connect(lambda row, _: self.select_product(row))

        self.tableWidgetOrders.setColumnCount(9)
        self.tableWidgetOrders.setHorizontalHeaderLabels([
            'ID', 'Дата', 'Клиент', 'Товар', 'Кол-во', 'Куда', 'Адрес/место', 'Сумма', 'Статус'
        ])
        self.tableWidgetOrders.cellClicked.connect(lambda row, _: self.select_order(row))

        self.pushButtonRefreshProducts.clicked.connect(self.load_products)
        self.pushButtonSearch.clicked.connect(self.search_products)
        self.pushButtonFilter.clicked.connect(self.filter_products)
        self.pushButtonSortUp.clicked.connect(self.sort_up)
        self.pushButtonSortDown.clicked.connect(self.sort_down)
        self.pushButtonAddProduct.clicked.connect(self.add_product)
        self.pushButtonEditProduct.clicked.connect(self.edit_product)
        self.pushButtonDeleteProduct.clicked.connect(self.delete_product)

        self.pushButtonRefreshOrders.clicked.connect(self.load_orders)
        self.pushButtonAddOrder.clicked.connect(self.add_order)
        self.pushButtonEditOrder.clicked.connect(self.edit_order)
        self.pushButtonDeleteOrder.clicked.connect(self.delete_order)
        self.pushButtonLogout.clicked.connect(self.back_to_login)

        self.load_products()
        self.load_orders()

    def show_products(self, rows):
        self.tableWidgetProducts.setRowCount(len(rows))
        for i, row in enumerate(rows):
            self.tableWidgetProducts.setItem(i, 0, QTableWidgetItem(str(row['product_id'])))
            self.tableWidgetProducts.setItem(i, 1, QTableWidgetItem(row['product_name']))
            self.tableWidgetProducts.setItem(i, 2, QTableWidgetItem(row.get('description') or ''))
            self.tableWidgetProducts.setItem(i, 3, QTableWidgetItem(f"{float(row['price']):.2f}"))
            self.tableWidgetProducts.setItem(i, 4, QTableWidgetItem(row['category_name']))
            self.tableWidgetProducts.setItem(i, 5, QTableWidgetItem(row.get('image') or ''))
        self.statusbar.showMessage(f'Товаров: {len(rows)}')

    def load_products(self):
        self.show_products(all_products())

    def search_products(self):
        self.show_products(search_products(self.lineEditSearch.text()))

    def filter_products(self):
        category_id = self.comboBoxCategory.currentData()
        if category_id:
            rows = products_by_category(category_id)
        else:
            rows = all_products()
        self.show_products(rows)

    def sort_up(self):
        self.show_products(products_sorted(self.comboBoxSort.currentText(), 'ASC'))

    def sort_down(self):
        self.show_products(products_sorted(self.comboBoxSort.currentText(), 'DESC'))

    def select_product(self, row):
        self.selected_product_id = int(self.tableWidgetProducts.item(row, 0).text())

    def add_product(self):
        dialog = product_dialog(parent=self)
        if dialog.exec():
            self.load_products()

    def edit_product(self):
        if not self.selected_product_id:
            QMessageBox.warning(self, 'Ошибка', 'Выберите товар в таблице')
            return

        product = one_product(self.selected_product_id)
        dialog = product_dialog(product, self)
        if dialog.exec():
            self.load_products()

    def delete_product(self):
        if not self.selected_product_id:
            QMessageBox.warning(self, 'Ошибка', 'Выберите товар в таблице')
            return

        ok = delete_product(self.selected_product_id)
        if ok:
            self.selected_product_id = None
            self.load_products()
        else:
            QMessageBox.warning(self, 'Ошибка', 'Товар не удален')

    def load_orders(self):
        rows = all_orders()
        self.tableWidgetOrders.setRowCount(len(rows))
        for i, row in enumerate(rows):
            self.tableWidgetOrders.setItem(i, 0, QTableWidgetItem(str(row['order_id'])))
            self.tableWidgetOrders.setItem(i, 1, QTableWidgetItem(str(row['order_date'])))
            self.tableWidgetOrders.setItem(i, 2, QTableWidgetItem(row['client_name']))
            self.tableWidgetOrders.setItem(i, 3, QTableWidgetItem(row['product_name']))
            self.tableWidgetOrders.setItem(i, 4, QTableWidgetItem(str(row['quantity'])))
            self.tableWidgetOrders.setItem(i, 5, QTableWidgetItem(row['destination_name']))
            self.tableWidgetOrders.setItem(i, 6, QTableWidgetItem(row['delivery_place']))
            self.tableWidgetOrders.setItem(i, 7, QTableWidgetItem(f"{float(row['total_amount']):.2f}"))
            self.tableWidgetOrders.setItem(i, 8, QTableWidgetItem(row['status_name']))

    def select_order(self, row):
        self.selected_order_id = int(self.tableWidgetOrders.item(row, 0).text())

    def add_order(self):
        dialog = admin_order_dialog(parent=self)
        if dialog.exec():
            self.load_orders()

    def edit_order(self):
        if not self.selected_order_id:
            QMessageBox.warning(self, 'Ошибка', 'Выберите заказ в таблице')
            return

        order = one_order(self.selected_order_id)
        dialog = admin_order_dialog(order, self)
        if dialog.exec():
            self.load_orders()

    def delete_order(self):
        if not self.selected_order_id:
            QMessageBox.warning(self, 'Ошибка', 'Выберите заказ в таблице')
            return

        ok = delete_order(self.selected_order_id)
        if ok:
            self.selected_order_id = None
            self.load_orders()
        else:
            QMessageBox.warning(self, 'Ошибка', 'Заказ не удален')

    def back_to_login(self):
        from auth.auth import login_window
        self.win = login_window()
        self.win.show()
        self.close()
