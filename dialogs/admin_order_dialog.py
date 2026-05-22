from PyQt6.QtWidgets import QDialog, QMessageBox
from database.db import (
    all_clients, all_products, all_destinations, all_statuses,
    add_order, edit_order
)
from ui.admin_order_dialog import Ui_AdminOrderDialog


class admin_order_dialog(QDialog, Ui_AdminOrderDialog):
    def __init__(self, order=None, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.order = order
        self.products = all_products()

        for row in all_clients():
            self.comboBoxClient.addItem(row['full_name'], row['user_id'])
        for row in self.products:
            self.comboBoxProduct.addItem(row['product_name'], row['product_id'])
        for row in all_destinations():
            self.comboBoxDestination.addItem(row['destination_name'], row['destination_id'])
        for row in all_statuses():
            self.comboBoxStatus.addItem(row['status_name'], row['status_id'])

        if order:
            self.comboBoxClient.setCurrentIndex(self.comboBoxClient.findData(order['user_id']))
            self.comboBoxProduct.setCurrentIndex(self.comboBoxProduct.findData(order['product_id']))
            self.spinBoxQuantity.setValue(order['quantity'])
            self.comboBoxDestination.setCurrentIndex(self.comboBoxDestination.findData(order['destination_id']))
            self.lineEditPlace.setText(order['delivery_place'])
            self.comboBoxStatus.setCurrentIndex(self.comboBoxStatus.findData(order['status_id']))

        self.comboBoxProduct.currentIndexChanged.connect(self.update_total)
        self.spinBoxQuantity.valueChanged.connect(self.update_total)
        self.buttonBox.accepted.connect(self.save_order)
        self.buttonBox.rejected.connect(self.reject)
        self.update_total()

    def current_price(self):
        product_id = self.comboBoxProduct.currentData()
        for product in self.products:
            if product['product_id'] == product_id:
                return float(product['price'])
        return 0

    def update_total(self):
        total = self.current_price() * self.spinBoxQuantity.value()
        self.labelTotal.setText(f'Сумма: {total:.2f} ₽')

    def save_order(self):
        place = self.lineEditPlace.text()
        if not place:
            QMessageBox.warning(self, 'Ошибка', 'Введите адрес или место получения')
            return

        if self.order:
            ok = edit_order(
                self.order['order_id'],
                self.comboBoxClient.currentData(),
                self.comboBoxProduct.currentData(),
                self.spinBoxQuantity.value(),
                self.comboBoxDestination.currentData(),
                place,
                self.comboBoxStatus.currentData()
            )
        else:
            ok = add_order(
                self.comboBoxClient.currentData(),
                self.comboBoxProduct.currentData(),
                self.spinBoxQuantity.value(),
                self.comboBoxDestination.currentData(),
                place,
                self.comboBoxStatus.currentData()
            )

        if ok:
            self.accept()
        else:
            QMessageBox.warning(self, 'Ошибка', 'Заказ не сохранен')
