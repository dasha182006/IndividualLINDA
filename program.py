from PyQt5.QtCore import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
import sys
import sqlite3
import os
from login import Ui_Dialog as login_interface
from main import Ui_MainWindow as main_interface
from furniture_dialog import Ui_FurnitureDialog as furniture_interface
from client_dialog import Ui_ClientDialog as client_interface
from order_dialog import Ui_OrderDialog as order_interface

# Глобальные переменные
role = 'Гость'
fio = ''
login = ''

class FurnitureDialog(QDialog):
    def __init__(self, parent=None, record_id=None):
        QDialog.__init__(self, parent)
        self.ui = furniture_interface()
        self.ui.setupUi(self)
        self.record_id = record_id
        
        if record_id:
            self.setWindowTitle("Редактирование гарнитура")
            self.load_data()
    
    def load_data(self):
        try:
            cursor.execute("SELECT * FROM МебельныйГарнитур WHERE КодПродукции=?", [self.record_id])
            data = cursor.fetchone()
            if data:
                self.ui.lineEdit_name.setText(data[1])
                self.ui.comboBox_type.setCurrentText(data[2])
                self.ui.lineEdit_country.setText(data[3])
                self.ui.spinBox_items.setValue(data[4])
                self.ui.comboBox_material.setCurrentText(data[5])
                self.ui.lineEdit_upholstery.setText(data[6] or "")
                self.ui.doubleSpinBox_price.setValue(data[7])
        except Exception as e:
            print(f"Ошибка загрузки данных: {e}")
    
    def get_data(self):
        return {
            'name': self.ui.lineEdit_name.text().strip(),
            'type': self.ui.comboBox_type.currentText(),
            'country': self.ui.lineEdit_country.text().strip(),
            'items': self.ui.spinBox_items.value(),
            'material': self.ui.comboBox_material.currentText(),
            'upholstery': self.ui.lineEdit_upholstery.text().strip(),
            'price': self.ui.doubleSpinBox_price.value()
        }


class ClientDialog(QDialog):
    def __init__(self, parent=None, record_id=None):
        QDialog.__init__(self, parent)
        self.ui = client_interface()
        self.ui.setupUi(self)
        self.record_id = record_id
        
        if record_id:
            self.setWindowTitle("Редактирование клиента")
            self.load_data()
    
    def load_data(self):
        try:
            cursor.execute("SELECT * FROM Клиент WHERE НомерКлиента=?", [self.record_id])
            data = cursor.fetchone()
            if data:
                self.ui.lineEdit_surname.setText(data[1])
                self.ui.lineEdit_name.setText(data[2])
                self.ui.lineEdit_patronymic.setText(data[3] or "")
                self.ui.spinBox_discount.setValue(data[4])
        except Exception as e:
            print(f"Ошибка загрузки данных: {e}")
    
    def get_data(self):
        return {
            'surname': self.ui.lineEdit_surname.text().strip(),
            'name': self.ui.lineEdit_name.text().strip(),
            'patronymic': self.ui.lineEdit_patronymic.text().strip(),
            'discount': self.ui.spinBox_discount.value()
        }


class OrderDialog(QDialog):
    def __init__(self, parent=None, record_id=None):
        QDialog.__init__(self, parent)
        self.ui = order_interface()
        self.ui.setupUi(self)
        self.record_id = record_id
        
        self.load_clients()
        self.load_furniture()
        
        if record_id:
            self.setWindowTitle("Редактирование заказа")
            self.load_data()
    
    def load_clients(self):
        try:
            self.ui.comboBox_client.clear()
            self.ui.comboBox_client.addItem("— Выберите клиента —", None)
            cursor.execute("SELECT НомерКлиента, Фамилия || ' ' || Имя || ' ' || Отчество FROM Клиент")
            for cid, name in cursor.fetchall():
                self.ui.comboBox_client.addItem(name, cid)
        except Exception as e:
            print(f"Ошибка загрузки клиентов: {e}")
    
    def load_furniture(self):
        try:
            self.ui.comboBox_furniture.clear()
            self.ui.comboBox_furniture.addItem("— Выберите гарнитур —", None)
            cursor.execute("SELECT КодПродукции, Название FROM МебельныйГарнитур")
            for fid, name in cursor.fetchall():
                self.ui.comboBox_furniture.addItem(name, fid)
        except Exception as e:
            print(f"Ошибка загрузки гарнитуров: {e}")
    
    def load_data(self):
        try:
            cursor.execute("SELECT * FROM Заказ WHERE НомерЗаказа=?", [self.record_id])
            data = cursor.fetchone()
            if data:
                idx = self.ui.comboBox_client.findData(data[1])
                if idx >= 0:
                    self.ui.comboBox_client.setCurrentIndex(idx)
                
                idx = self.ui.comboBox_furniture.findData(data[2])
                if idx >= 0:
                    self.ui.comboBox_furniture.setCurrentIndex(idx)
        except Exception as e:
            print(f"Ошибка загрузки данных: {e}")
    
    def get_data(self):
        return {
            'client_id': self.ui.comboBox_client.currentData(),
            'furniture_id': self.ui.comboBox_furniture.currentData()
        }


class mainWindow(QMainWindow):
    def __init__(self):
        QMainWindow.__init__(self)
        self.ui = main_interface()
        self.ui.setupUi(self)
        
        # Подключаем кнопки
        self.ui.action_exit.triggered.connect(self.logout)
        self.ui.btn_refresh.clicked.connect(self.load_table)
        self.ui.btn_add.clicked.connect(self.add_record)
        self.ui.btn_edit.clicked.connect(self.edit_record)
        self.ui.btn_del.clicked.connect(self.delete_record)
        
        self.ui.comboBox_tables.currentIndexChanged.connect(self.load_table)
        self.ui.lineEdit_search.textChanged.connect(self.load_table)
        self.ui.comboBox_sort.currentIndexChanged.connect(self.load_table)
        self.ui.radioButton_asc.toggled.connect(self.load_table)
        self.ui.radioButton_desc.toggled.connect(self.load_table)
        
        self.ui.tableWidget.itemDoubleClicked.connect(self.edit_record)
        
        # Загружаем первую таблицу
        self.load_table()
        self.set_roles(role, fio, login)
    
    def get_current_table(self):
        """Получить название текущей таблицы"""
        tables = {
            0: "МебельныйГарнитур",
            1: "Клиент",
            2: "Заказ"
        }
        return tables.get(self.ui.comboBox_tables.currentIndex(), "МебельныйГарнитур")
    
    def get_id_column(self, table):
        """Получить название ID колонки для таблицы"""
        id_columns = {
            "МебельныйГарнитур": "КодПродукции",
            "Клиент": "НомерКлиента",
            "Заказ": "НомерЗаказа"
        }
        return id_columns.get(table, "id")
    
    def load_table(self):
        """Загрузка данных из выбранной таблицы"""
        try:
            table = self.get_current_table()
            
            # Получаем список колонок
            cursor.execute(f"PRAGMA table_info({table})")
            columns = cursor.fetchall()
            column_names = [col[1] for col in columns]
            
            # Формируем запрос с поиском
            search_text = self.ui.lineEdit_search.text()
            sort_col = self.ui.comboBox_sort.currentText()
            sort_order = "ASC" if self.ui.radioButton_asc.isChecked() else "DESC"
            
            sql = f"SELECT * FROM {table}"
            params = []
            
            if search_text:
                where_clauses = []
                for col in column_names:
                    if col not in ['КодПродукции', 'НомерКлиента', 'НомерЗаказа']:
                        where_clauses.append(f"{col} LIKE ?")
                        params.append(f"%{search_text}%")
                if where_clauses:
                    sql += " WHERE " + " OR ".join(where_clauses)
            
            if sort_col and sort_col != "Без сортировки" and sort_col in column_names:
                sql += f" ORDER BY {sort_col} {sort_order}"
            
            cursor.execute(sql, params)
            data = cursor.fetchall()
            
            # Настройка таблицы
            self.ui.tableWidget.setColumnCount(len(column_names))
            self.ui.tableWidget.setHorizontalHeaderLabels(column_names)
            self.ui.tableWidget.setRowCount(len(data))
            
            # Заполняем данные
            for row, record in enumerate(data):
                for col, value in enumerate(record):
                    item = QTableWidgetItem(str(value))
                    if col == 0:
                        item.record_id = value
                    self.ui.tableWidget.setItem(row, col, item)
            
            self.ui.tableWidget.resizeColumnsToContents()
            
            # Обновляем список сортировки
            self.ui.comboBox_sort.blockSignals(True)
            current_sort = self.ui.comboBox_sort.currentText()
            self.ui.comboBox_sort.clear()
            self.ui.comboBox_sort.addItem("Без сортировки")
            self.ui.comboBox_sort.addItems(column_names)
            
            if current_sort in column_names:
                self.ui.comboBox_sort.setCurrentText(current_sort)
            self.ui.comboBox_sort.blockSignals(False)
            
            self.ui.statusbar.showMessage(f"Загружено записей: {len(data)}")
            
        except Exception as e:
            print(f"Ошибка загрузки: {e}")
            import traceback
            traceback.print_exc()
    
    def add_record(self):
        """Добавление записи"""
        if role not in ['Администратор', 'Менеджер']:
            QMessageBox.warning(self, "Доступ запрещен", "Недостаточно прав!")
            return
        
        table = self.get_current_table()
        
        if table == "МебельныйГарнитур":
            dialog = FurnitureDialog(self)
            if dialog.exec_():
                data = dialog.get_data()
                if not data['name'] or not data['country']:
                    QMessageBox.warning(self, "Ошибка", "Заполните обязательные поля!")
                    return
                
                try:
                    # Получаем новый ID
                    cursor.execute("SELECT MAX(КодПродукции) FROM МебельныйГарнитур")
                    max_id = cursor.fetchone()[0]
                    new_id = 1 if max_id is None else max_id + 1
                    
                    cursor.execute('''
                        INSERT INTO МебельныйГарнитур 
                        (КодПродукции, Название, ТипГарнитура, "Страна-производитель", 
                         КоличествоПредметов, Материал, Обивка, Цена)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    ''', (new_id, data['name'], data['type'], data['country'], 
                          data['items'], data['material'], data['upholstery'] or None, 
                          data['price']))
                    
                    conn.commit()
                    self.load_table()
                    QMessageBox.information(self, "Успех", "Гарнитур добавлен!")
                except Exception as e:
                    QMessageBox.critical(self, "Ошибка", str(e))
        
        elif table == "Клиент":
            dialog = ClientDialog(self)
            if dialog.exec_():
                data = dialog.get_data()
                if not data['surname'] or not data['name']:
                    QMessageBox.warning(self, "Ошибка", "Заполните фамилию и имя!")
                    return
                
                try:
                    cursor.execute("SELECT MAX(НомерКлиента) FROM Клиент")
                    max_id = cursor.fetchone()[0]
                    new_id = 1 if max_id is None else max_id + 1
                    
                    cursor.execute('''
                        INSERT INTO Клиент (НомерКлиента, Фамилия, Имя, Отчество, Скидка)
                        VALUES (?, ?, ?, ?, ?)
                    ''', (new_id, data['surname'], data['name'], 
                          data['patronymic'] or None, data['discount']))
                    
                    conn.commit()
                    self.load_table()
                    QMessageBox.information(self, "Успех", "Клиент добавлен!")
                except Exception as e:
                    QMessageBox.critical(self, "Ошибка", str(e))
        
        elif table == "Заказ":
            dialog = OrderDialog(self)
            if dialog.exec_():
                data = dialog.get_data()
                if not data['client_id'] or not data['furniture_id']:
                    QMessageBox.warning(self, "Ошибка", "Выберите клиента и гарнитур!")
                    return
                
                try:
                    cursor.execute("SELECT MAX(НомерЗаказа) FROM Заказ")
                    max_id = cursor.fetchone()[0]
                    new_id = 1 if max_id is None else max_id + 1
                    
                    cursor.execute('''
                        INSERT INTO Заказ (НомерЗаказа, НомерКлиента, КодПродукции)
                        VALUES (?, ?, ?)
                    ''', (new_id, data['client_id'], data['furniture_id']))
                    
                    conn.commit()
                    self.load_table()
                    QMessageBox.information(self, "Успех", "Заказ добавлен!")
                except Exception as e:
                    QMessageBox.critical(self, "Ошибка", str(e))
    
    def edit_record(self, item):
        """Редактирование записи"""
        if role not in ['Администратор', 'Менеджер']:
            QMessageBox.warning(self, "Доступ запрещен", "Недостаточно прав!")
            return
        
        row = self.ui.tableWidget.currentRow()
        if row < 0:
            return
        
        record_id = self.ui.tableWidget.item(row, 0).record_id
        table = self.get_current_table()
        
        if table == "МебельныйГарнитур":
            dialog = FurnitureDialog(self, record_id)
            if dialog.exec_():
                data = dialog.get_data()
                if not data['name'] or not data['country']:
                    QMessageBox.warning(self, "Ошибка", "Заполните обязательные поля!")
                    return
                
                try:
                    cursor.execute('''
                        UPDATE МебельныйГарнитур 
                        SET Название=?, ТипГарнитура=?, "Страна-производитель"=?, 
                            КоличествоПредметов=?, Материал=?, Обивка=?, Цена=?
                        WHERE КодПродукции=?
                    ''', (data['name'], data['type'], data['country'], data['items'],
                          data['material'], data['upholstery'] or None, data['price'], record_id))
                    
                    conn.commit()
                    self.load_table()
                    QMessageBox.information(self, "Успех", "Гарнитур обновлен!")
                except Exception as e:
                    QMessageBox.critical(self, "Ошибка", str(e))
        
        elif table == "Клиент":
            dialog = ClientDialog(self, record_id)
            if dialog.exec_():
                data = dialog.get_data()
                if not data['surname'] or not data['name']:
                    QMessageBox.warning(self, "Ошибка", "Заполните фамилию и имя!")
                    return
                
                try:
                    cursor.execute('''
                        UPDATE Клиент 
                        SET Фамилия=?, Имя=?, Отчество=?, Скидка=?
                        WHERE НомерКлиента=?
                    ''', (data['surname'], data['name'], data['patronymic'] or None, 
                          data['discount'], record_id))
                    
                    conn.commit()
                    self.load_table()
                    QMessageBox.information(self, "Успех", "Клиент обновлен!")
                except Exception as e:
                    QMessageBox.critical(self, "Ошибка", str(e))
        
        elif table == "Заказ":
            dialog = OrderDialog(self, record_id)
            if dialog.exec_():
                data = dialog.get_data()
                if not data['client_id'] or not data['furniture_id']:
                    QMessageBox.warning(self, "Ошибка", "Выберите клиента и гарнитур!")
                    return
                
                try:
                    cursor.execute('''
                        UPDATE Заказ 
                        SET НомерКлиента=?, КодПродукции=?
                        WHERE НомерЗаказа=?
                    ''', (data['client_id'], data['furniture_id'], record_id))
                    
                    conn.commit()
                    self.load_table()
                    QMessageBox.information(self, "Успех", "Заказ обновлен!")
                except Exception as e:
                    QMessageBox.critical(self, "Ошибка", str(e))
    
    def delete_record(self):
        """Удаление записи"""
        if role != 'Администратор':
            QMessageBox.warning(self, "Доступ запрещен", "Только администратор может удалять записи!")
            return
        
        row = self.ui.tableWidget.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Внимание", "Выберите запись для удаления")
            return
        
        record_id = self.ui.tableWidget.item(row, 0).record_id
        table = self.get_current_table()
        id_column = self.get_id_column(table)
        
        # Проверка на наличие связанных записей
        if table == "МебельныйГарнитур":
            cursor.execute("SELECT COUNT(*) FROM Заказ WHERE КодПродукции=?", [record_id])
            if cursor.fetchone()[0] > 0:
                QMessageBox.critical(self, "Ошибка", "Нельзя удалить - есть связанные заказы!")
                return
            
        elif table == "Клиент":
            cursor.execute("SELECT COUNT(*) FROM Заказ WHERE НомерКлиента=?", [record_id])
            if cursor.fetchone()[0] > 0:
                QMessageBox.critical(self, "Ошибка", "Нельзя удалить - есть связанные заказы!")
                return
        
        reply = QMessageBox.question(self, "Подтверждение", f"Удалить запись?",
                                     QMessageBox.Yes | QMessageBox.No)
        
        if reply == QMessageBox.Yes:
            try:
                cursor.execute(f"DELETE FROM {table} WHERE {id_column}=?", [record_id])
                conn.commit()
                self.load_table()
                QMessageBox.information(self, "Успех", "Запись удалена!")
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", str(e))
    
    def set_roles(self, r, f, l):
        """Установка ролей"""
        global role, fio, login
        role, fio, login = r, f, l
        self.ui.label_user.setText(fio if fio else role)
        
        # Настройка доступа
        is_admin = (role == 'Администратор')
        is_manager = (role == 'Менеджер')
        
        self.ui.btn_add.setEnabled(is_admin or is_manager)
        self.ui.btn_edit.setEnabled(is_admin or is_manager)
        self.ui.btn_del.setEnabled(is_admin)
    
    def logout(self):
        """Выход из системы"""
        self.hide()
        login_win.ui.lineEdit.setText('')
        login_win.ui.lineEdit_2.setText('')
        login_win.show()


class loginWindow(QDialog):
    def __init__(self):
        QDialog.__init__(self)
        self.ui = login_interface()
        self.ui.setupUi(self)
        
        self.ui.buttonBox.accepted.connect(self.login)
        self.ui.buttonBox.rejected.connect(self.login_as_guest)
    
    def login(self):
        global role, fio, login
        username = self.ui.lineEdit.text()
        password = self.ui.lineEdit_2.text()
        
        # Тестовые пользователи
        if username == "admin" and password == "admin":
            role, fio, login = "Администратор", "Администратор", "admin"
            QMessageBox.information(self, "Успех", "Добро пожаловать, Администратор!")
            main_win.set_roles(role, fio, login)
            main_win.show()
            self.accept()
        elif username == "manager" and password == "123":
            role, fio, login = "Менеджер", "Иванов Иван", "manager"
            QMessageBox.information(self, "Успех", "Добро пожаловать, Иванов Иван!")
            main_win.set_roles(role, fio, login)
            main_win.show()
            self.accept()
        else:
            QMessageBox.warning(self, "Ошибка", "Неверный логин или пароль")
    
    def login_as_guest(self):
        global role, fio, login
        role, fio, login = "Гость", "", ""
        QMessageBox.information(self, "Информация", "Вы вошли как Гость")
        main_win.set_roles(role, fio, login)
        main_win.show()
        self.accept()


# Подключение к базе данных
if os.path.exists('LINDA.db'):
    conn = sqlite3.connect('LINDA.db')
    print("Подключено к LINDA.db")
else:
    conn = sqlite3.connect('furniture.db')
    print("Подключено к furniture.db")
cursor = conn.cursor()

# Запуск приложения
app = QApplication(sys.argv)

# Настройка стиля
app.setStyle(QStyleFactory.create("Fusion"))
pal = app.palette()
pal.setColor(QPalette.Window, QColor('#FFFFFF'))
pal.setColor(QPalette.Button, QColor('#7FFF00'))
pal.setColor(QPalette.Base, QColor('#00FA9A'))
app.setPalette(pal)

font = QFont('Times New Roman', 12)
app.setFont(font)

main_win = mainWindow()
login_win = loginWindow()
login_win.show()

sys.exit(app.exec_())

cursor.close()
conn.close()
