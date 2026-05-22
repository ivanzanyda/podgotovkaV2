# day4_V1

Упрощенный проект для подготовки к экзамену: PyQt6 + MySQL.

Главное изменение: окна сначала делаются в Qt Designer как `.ui`, затем преобразуются в `.py` через `pyuic6` и используются в коде через `Ui_*` + `setupUi(self)`.

## Логины

```text
client / client123
client2 / client123
manager / manager123
admin / admin123
```

## Как запустить

1. В MySQL Workbench выполнить файл:

```text
database/day4_v1.sql
```

2. Установить зависимости:

```bash
pip install -r requirements.txt
```

3. Запустить:

```bash
python main.py
```

## Подключение к БД

Подключение написано прямо в функции `db_connect()` в файле `database/db.py`:

```python
host='localhost'
user='root'
password='root'
database='day4_v1'
```

Отдельного `DB_CONFIG` нет.

## UI

В папке `ui` лежат исходные `.ui` файлы и готовые `.py` файлы после преобразования:

```text
mainwindow.ui              -> mainwindow.py
client_window.ui           -> client_window.py
manager_window.ui          -> manager_window.py
admin_window.ui            -> admin_window.py
order_dialog.ui            -> order_dialog.py
product_dialog.ui          -> product_dialog.py
admin_order_dialog.ui      -> admin_order_dialog.py
```

Пример команды для экзамена:

```bash
pyuic6 ui/mainwindow.ui -o ui/mainwindow.py
pyuic6 ui/client_window.ui -o ui/client_window.py
pyuic6 ui/manager_window.ui -o ui/manager_window.py
pyuic6 ui/admin_window.ui -o ui/admin_window.py
pyuic6 ui/order_dialog.ui -o ui/order_dialog.py
pyuic6 ui/product_dialog.ui -o ui/product_dialog.py
pyuic6 ui/admin_order_dialog.ui -o ui/admin_order_dialog.py
```

В Python-файлах окна подключаются так:

```python
from ui.client_window import Ui_ClientWindow

class client_window(QMainWindow, Ui_ClientWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
```

## Карточка товара

Карточка находится в `users/product_card.py`.

Она сделана максимально просто:

```text
картинка слева | информация по центру | цена справа
```

Отдельной функции `load_image` нет. Путь до картинок задаётся в окне так:

```python
self.images_dir = 'resources/images'
```

## Функционал

Клиент:
- смотрит товары карточками;
- нажимает на карточку и оформляет заказ;
- видит свои заказы.

Менеджер:
- смотрит товары;
- ищет, фильтрует и сортирует товары;
- смотрит заказы;
- меняет статус выбранного заказа.

Администратор:
- смотрит, добавляет, редактирует и удаляет товары;
- смотрит, добавляет, редактирует и удаляет заказы.

## Сборка EXE

На Windows можно запустить:

```bat
build_exe.bat
```

Файл EXE появится в папке `dist`.
