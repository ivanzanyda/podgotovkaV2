from PyQt6 import QtCore, QtWidgets


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName('MainWindow')
        MainWindow.resize(420, 260)
        self.centralwidget = QtWidgets.QWidget(parent=MainWindow)
        self.centralwidget.setObjectName('centralwidget')
        self.verticalLayout = QtWidgets.QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName('verticalLayout')

        self.labelTitle = QtWidgets.QLabel(parent=self.centralwidget)
        self.labelTitle.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.labelTitle.setObjectName('labelTitle')
        self.verticalLayout.addWidget(self.labelTitle)

        self.formLayout = QtWidgets.QFormLayout()
        self.formLayout.setObjectName('formLayout')
        self.labelLogin = QtWidgets.QLabel(parent=self.centralwidget)
        self.labelLogin.setObjectName('labelLogin')
        self.formLayout.setWidget(0, QtWidgets.QFormLayout.ItemRole.LabelRole, self.labelLogin)
        self.lineEditLogin = QtWidgets.QLineEdit(parent=self.centralwidget)
        self.lineEditLogin.setObjectName('lineEditLogin')
        self.formLayout.setWidget(0, QtWidgets.QFormLayout.ItemRole.FieldRole, self.lineEditLogin)
        self.labelPassword = QtWidgets.QLabel(parent=self.centralwidget)
        self.labelPassword.setObjectName('labelPassword')
        self.formLayout.setWidget(1, QtWidgets.QFormLayout.ItemRole.LabelRole, self.labelPassword)
        self.lineEditPassword = QtWidgets.QLineEdit(parent=self.centralwidget)
        self.lineEditPassword.setEchoMode(QtWidgets.QLineEdit.EchoMode.Password)
        self.lineEditPassword.setObjectName('lineEditPassword')
        self.formLayout.setWidget(1, QtWidgets.QFormLayout.ItemRole.FieldRole, self.lineEditPassword)
        self.verticalLayout.addLayout(self.formLayout)

        self.pushButtonLogin = QtWidgets.QPushButton(parent=self.centralwidget)
        self.pushButtonLogin.setObjectName('pushButtonLogin')
        self.verticalLayout.addWidget(self.pushButtonLogin)

        self.labelInfo = QtWidgets.QLabel(parent=self.centralwidget)
        self.labelInfo.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.labelInfo.setObjectName('labelInfo')
        self.verticalLayout.addWidget(self.labelInfo)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QtWidgets.QStatusBar(parent=MainWindow)
        self.statusbar.setObjectName('statusbar')
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle('Авторизация')
        self.labelTitle.setText('day4_V1')
        self.labelLogin.setText('Логин')
        self.labelPassword.setText('Пароль')
        self.pushButtonLogin.setText('Войти')
        self.labelInfo.setText('client/client123, manager/manager123, admin/admin123')
