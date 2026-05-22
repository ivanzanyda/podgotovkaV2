from PyQt6.QtWidgets import QMainWindow, QMessageBox
from database.db import check_login
from ui.mainwindow import Ui_MainWindow


class login_window(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.pushButtonLogin.clicked.connect(self.login)

    def login(self):
        username = self.lineEditLogin.text()
        password = self.lineEditPassword.text()

        if not username or not password:
            QMessageBox.warning(self, 'Ошибка', 'Введите логин и пароль')
            return

        user = check_login(username, password)
        if not user:
            QMessageBox.warning(self, 'Ошибка', 'Неверный логин или пароль')
            return

        if user['role_name'] == 'client':
            from users.client import client_window
            self.win = client_window(user['user_id'], user['full_name'])
        elif user['role_name'] == 'manager':
            from users.manager import manager_window
            self.win = manager_window(user['full_name'])
        else:
            from users.admin import admin_window
            self.win = admin_window(user['full_name'])

        self.win.show()
        self.close()
