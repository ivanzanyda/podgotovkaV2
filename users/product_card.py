from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import QFrame, QLabel, QHBoxLayout


class product_card(QFrame):
    clicked = pyqtSignal(int)

    def __init__(self, product, images_dir):
        super().__init__()
        self.product_id = product['product_id']

        self.setMinimumHeight(120)
        layout = QHBoxLayout(self)

        label_image = QLabel()
        label_image.setFixedSize(120, 100)
        label_image.setScaledContents(True)

        image_name = product.get('image')
        if image_name:
            label_image.setPixmap(QPixmap(f'{images_dir}/{image_name}'))
        else:
            label_image.setText('Нет фото')

        label_info = QLabel()
        label_info.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label_info.setText(
            f"{product['product_name']}\n"
            f"{product['category_name']}\n"
            f"{product.get('description') or ''}"
        )

        label_price = QLabel(f"{float(product['price']):.2f} ₽")
        label_price.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout.addWidget(label_image)
        layout.addWidget(label_info)
        layout.addWidget(label_price)

    def mousePressEvent(self, event):
        self.clicked.emit(self.product_id)
        super().mousePressEvent(event)
