from PyQt6.QtWidgets import QDialog, QMessageBox
from database.db import all_categories, add_product, edit_product
from ui.product_dialog import Ui_ProductDialog


class product_dialog(QDialog, Ui_ProductDialog):
    def __init__(self, product=None, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.product = product

        for row in all_categories():
            self.comboBoxCategory.addItem(row['category_name'], row['category_id'])

        if product:
            self.lineEditName.setText(product['product_name'])
            self.plainTextEditDescription.setPlainText(product.get('description') or '')
            self.doubleSpinBoxPrice.setValue(float(product['price']))
            self.lineEditImage.setText(product.get('image') or '')
            self.comboBoxCategory.setCurrentIndex(self.comboBoxCategory.findData(product['category_id']))

        self.buttonBox.accepted.connect(self.save_product)
        self.buttonBox.rejected.connect(self.reject)

    def save_product(self):
        name = self.lineEditName.text()
        price = self.doubleSpinBoxPrice.value()

        if not name or price <= 0:
            QMessageBox.warning(self, 'Ошибка', 'Введите название и цену')
            return

        if self.product:
            ok = edit_product(
                self.product['product_id'],
                name,
                self.plainTextEditDescription.toPlainText(),
                price,
                self.comboBoxCategory.currentData(),
                self.lineEditImage.text()
            )
        else:
            ok = add_product(
                name,
                self.plainTextEditDescription.toPlainText(),
                price,
                self.comboBoxCategory.currentData(),
                self.lineEditImage.text()
            )

        if ok:
            self.accept()
        else:
            QMessageBox.warning(self, 'Ошибка', 'Товар не сохранен')
