@echo off
pyuic6 ui\mainwindow.ui -o ui\mainwindow.py
pyuic6 ui\client_window.ui -o ui\client_window.py
pyuic6 ui\manager_window.ui -o ui\manager_window.py
pyuic6 ui\admin_window.ui -o ui\admin_window.py
pyuic6 ui\order_dialog.ui -o ui\order_dialog.py
pyuic6 ui\product_dialog.ui -o ui\product_dialog.py
pyuic6 ui\admin_order_dialog.ui -o ui\admin_order_dialog.py
pause
