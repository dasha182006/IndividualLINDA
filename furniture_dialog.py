# -*- coding: utf-8 -*-

from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_FurnitureDialog(object):
    def setupUi(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.resize(400, 350)  # Уменьшил высоту, так как убрали фото
        Dialog.setWindowTitle("Мебельный гарнитур")
        
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap("logo.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        Dialog.setWindowIcon(icon)
        
        self.gridLayout = QtWidgets.QGridLayout(Dialog)
        self.gridLayout.setObjectName("gridLayout")
        
        # Название
        self.label_name = QtWidgets.QLabel("Название:")
        self.gridLayout.addWidget(self.label_name, 0, 0, 1, 1)
        self.lineEdit_name = QtWidgets.QLineEdit()
        self.gridLayout.addWidget(self.lineEdit_name, 0, 1, 1, 2)
        
        # Тип
        self.label_type = QtWidgets.QLabel("Тип:")
        self.gridLayout.addWidget(self.label_type, 1, 0, 1, 1)
        self.comboBox_type = QtWidgets.QComboBox()
        self.comboBox_type.addItems(["Спальный", "Кухонный"])
        self.gridLayout.addWidget(self.comboBox_type, 1, 1, 1, 2)
        
        # Страна
        self.label_country = QtWidgets.QLabel("Страна:")
        self.gridLayout.addWidget(self.label_country, 2, 0, 1, 1)
        self.lineEdit_country = QtWidgets.QLineEdit()
        self.gridLayout.addWidget(self.lineEdit_country, 2, 1, 1, 2)
        
        # Количество предметов
        self.label_items = QtWidgets.QLabel("Кол-во предметов:")
        self.gridLayout.addWidget(self.label_items, 3, 0, 1, 1)
        self.spinBox_items = QtWidgets.QSpinBox()
        self.spinBox_items.setMinimum(1)
        self.spinBox_items.setMaximum(100)
        self.gridLayout.addWidget(self.spinBox_items, 3, 1, 1, 2)
        
        # Материал
        self.label_material = QtWidgets.QLabel("Материал:")
        self.gridLayout.addWidget(self.label_material, 4, 0, 1, 1)
        self.comboBox_material = QtWidgets.QComboBox()
        self.comboBox_material.addItems(["ДСП", "МДФ", "Массив дерева"])
        self.gridLayout.addWidget(self.comboBox_material, 4, 1, 1, 2)
        
        # Обивка
        self.label_upholstery = QtWidgets.QLabel("Обивка:")
        self.gridLayout.addWidget(self.label_upholstery, 5, 0, 1, 1)
        self.lineEdit_upholstery = QtWidgets.QLineEdit()
        self.lineEdit_upholstery.setPlaceholderText("Если есть")
        self.gridLayout.addWidget(self.lineEdit_upholstery, 5, 1, 1, 2)
        
        # Цена
        self.label_price = QtWidgets.QLabel("Цена:")
        self.gridLayout.addWidget(self.label_price, 6, 0, 1, 1)
        self.doubleSpinBox_price = QtWidgets.QDoubleSpinBox()
        self.doubleSpinBox_price.setMinimum(0)
        self.doubleSpinBox_price.setMaximum(9999999)
        self.doubleSpinBox_price.setSingleStep(1000)
        self.gridLayout.addWidget(self.doubleSpinBox_price, 6, 1, 1, 2)
        
        # ID (скрытое поле)
        self.lineEdit_id = QtWidgets.QLineEdit()
        self.lineEdit_id.setVisible(False)
        self.gridLayout.addWidget(self.lineEdit_id, 7, 0, 1, 1)
        
        # Кнопки
        self.buttonBox = QtWidgets.QDialogButtonBox()
        self.buttonBox.setOrientation(QtCore.Qt.Horizontal)
        self.buttonBox.setStandardButtons(QtWidgets.QDialogButtonBox.Cancel|QtWidgets.QDialogButtonBox.Ok)
        self.gridLayout.addWidget(self.buttonBox, 8, 0, 1, 3)

        self.retranslateUi(Dialog)
        self.buttonBox.accepted.connect(Dialog.accept)
        self.buttonBox.rejected.connect(Dialog.reject)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        self.label_name.setText(_translate("Dialog", "Название:"))
        self.label_type.setText(_translate("Dialog", "Тип:"))
        self.label_country.setText(_translate("Dialog", "Страна:"))
        self.label_items.setText(_translate("Dialog", "Кол-во предметов:"))
        self.label_material.setText(_translate("Dialog", "Материал:"))
        self.label_upholstery.setText(_translate("Dialog", "Обивка:"))
        self.label_price.setText(_translate("Dialog", "Цена:"))
