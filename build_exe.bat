@echo off
pyinstaller --noconfirm --onefile --windowed ^
 --add-data "ui;ui" ^
 --add-data "resources;resources" ^
 --add-data "database;database" ^
 main.py
pause
