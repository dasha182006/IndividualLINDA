# -*- coding: utf-8 -*-

from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1000, 700)
        MainWindow.setWindowTitle("Управление базой данных")
        
        # Устанавливаем иконку окна
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap("logo.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        MainWindow.setWindowIcon(icon)
        
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.gridLayout = QtWidgets.QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName("gridLayout")
        
        # Верхняя панель с пользователем и логотипом
        self.topLayout = QtWidgets.QHBoxLayout()
        self.topLayout.setObjectName("topLayout")
        
        # Слева - информация о пользователе (УВЕЛИЧЕНО)
        self.label_user = QtWidgets.QLabel("Гость")
        self.label_user.setAlignment(QtCore.Qt.AlignLeft)
        self.label_user.setStyleSheet("font-weight: bold; font-size: 22px; color: #2E8B57;")  # Увеличено до 22px
        self.topLayout.addWidget(self.label_user)
        
        # Растягивающийся промежуток между пользователем и логотипом
        self.topLayout.addStretch()
        
        # Справа - логотип
        self.label_logo = QtWidgets.QLabel()
        self.label_logo.setMinimumSize(QtCore.QSize(130, 130))
        self.label_logo.setMaximumSize(QtCore.QSize(150, 150))
        logo_pixmap = QtGui.QPixmap("logo.png")
        if not logo_pixmap.isNull():
            self.label_logo.setPixmap(logo_pixmap)
        self.label_logo.setScaledContents(True)
        self.label_logo.setAlignment(QtCore.Qt.AlignRight | QtCore.Qt.AlignVCenter)
        self.topLayout.addWidget(self.label_logo)
        
        # Добавляем верхнюю панель в основной layout
        self.gridLayout.addLayout(self.topLayout, 0, 0, 1, 4)
        
        # Выбор таблицы
        self.label_table = QtWidgets.QLabel("Выберите таблицу:")
        self.gridLayout.addWidget(self.label_table, 1, 0, 1, 1)
        
        self.comboBox_tables = QtWidgets.QComboBox()
        self.comboBox_tables.addItems(["Мебельные гарнитуры", "Клиенты", "Заказы"])
        self.gridLayout.addWidget(self.comboBox_tables, 1, 1, 1, 3)
        
        # Поиск
        self.label_search = QtWidgets.QLabel("Поиск:")
        self.gridLayout.addWidget(self.label_search, 2, 0, 1, 1)
        
        self.lineEdit_search = QtWidgets.QLineEdit()
        self.lineEdit_search.setPlaceholderText("Введите текст для поиска...")
        self.gridLayout.addWidget(self.lineEdit_search, 2, 1, 1, 3)
        
        # Сортировка
        self.label_sort = QtWidgets.QLabel("Сортировка:")
        self.gridLayout.addWidget(self.label_sort, 3, 0, 1, 1)
        
        self.comboBox_sort = QtWidgets.QComboBox()
        self.comboBox_sort.addItem("Без сортировки")
        self.gridLayout.addWidget(self.comboBox_sort, 3, 1, 1, 1)
        
        self.radioButton_asc = QtWidgets.QRadioButton("По возрастанию")
        self.radioButton_asc.setChecked(True)
        self.gridLayout.addWidget(self.radioButton_asc, 3, 2, 1, 1)
        
        self.radioButton_desc = QtWidgets.QRadioButton("По убыванию")
        self.gridLayout.addWidget(self.radioButton_desc, 3, 3, 1, 1)
        
        # Таблица для отображения данных
        self.tableWidget = QtWidgets.QTableWidget()
        self.tableWidget.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        self.tableWidget.setSelectionMode(QtWidgets.QAbstractItemView.SingleSelection)
        self.tableWidget.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.tableWidget.setObjectName("tableWidget")
        self.gridLayout.addWidget(self.tableWidget, 4, 0, 1, 4)
        
        # Кнопки управления
        self.btn_add = QtWidgets.QPushButton("Добавить")
        self.gridLayout.addWidget(self.btn_add, 5, 0, 1, 1)
        
        self.btn_edit = QtWidgets.QPushButton("Изменить")
        self.gridLayout.addWidget(self.btn_edit, 5, 1, 1, 1)
        
        self.btn_del = QtWidgets.QPushButton("Удалить")
        self.gridLayout.addWidget(self.btn_del, 5, 2, 1, 1)
        
        self.btn_refresh = QtWidgets.QPushButton("Обновить")
        self.gridLayout.addWidget(self.btn_refresh, 5, 3, 1, 1)
        
        # Настройка растяжения
        self.gridLayout.setRowStretch(4, 1)
        self.gridLayout.setColumnStretch(1, 1)
        self.gridLayout.setColumnStretch(2, 1)
        self.gridLayout.setColumnStretch(3, 1)
        
        MainWindow.setCentralWidget(self.centralwidget)
        
        # Меню
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 1000, 21))
        self.menu = QtWidgets.QMenu(self.menubar)
        self.menu.setObjectName("menu")
        self.action_exit = QtWidgets.QAction(MainWindow)
        self.action_exit.setObjectName("action_exit")
        self.menu.addAction(self.action_exit)
        self.menubar.addAction(self.menu.menuAction())
        MainWindow.setMenuBar(self.menubar)
        
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Управление базой данных"))
        self.menu.setTitle(_translate("MainWindow", "Меню"))
        self.action_exit.setText(_translate("MainWindow", "Выход"))
        self.label_table.setText(_translate("MainWindow", "Выберите таблицу:"))
        self.label_search.setText(_translate("MainWindow", "Поиск:"))
        self.label_sort.setText(_translate("MainWindow", "Сортировка:"))
        self.radioButton_asc.setText(_translate("MainWindow", "По возрастанию"))
        self.radioButton_desc.setText(_translate("MainWindow", "По убыванию"))
        self.btn_add.setText(_translate("MainWindow", "Добавить"))
        self.btn_edit.setText(_translate("MainWindow", "Изменить"))
        self.btn_del.setText(_translate("MainWindow", "Удалить"))
        self.btn_refresh.setText(_translate("MainWindow", "Обновить"))


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())
