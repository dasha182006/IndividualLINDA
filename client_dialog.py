# -*- coding: utf-8 -*-

from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_ClientDialog(object):
    def setupUi(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.resize(350, 250)
        Dialog.setWindowTitle("Клиент")
        
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap("logo.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        Dialog.setWindowIcon(icon)
        
        self.gridLayout = QtWidgets.QGridLayout(Dialog)
        self.gridLayout.setObjectName("gridLayout")
        
        # Фамилия
        self.label_surname = QtWidgets.QLabel("Фамилия:")
        self.gridLayout.addWidget(self.label_surname, 0, 0, 1, 1)
        self.lineEdit_surname = QtWidgets.QLineEdit()
        self.gridLayout.addWidget(self.lineEdit_surname, 0, 1, 1, 1)
        
        # Имя
        self.label_name = QtWidgets.QLabel("Имя:")
        self.gridLayout.addWidget(self.label_name, 1, 0, 1, 1)
        self.lineEdit_name = QtWidgets.QLineEdit()
        self.gridLayout.addWidget(self.lineEdit_name, 1, 1, 1, 1)
        
        # Отчество
        self.label_patronymic = QtWidgets.QLabel("Отчество:")
        self.gridLayout.addWidget(self.label_patronymic, 2, 0, 1, 1)
        self.lineEdit_patronymic = QtWidgets.QLineEdit()
        self.gridLayout.addWidget(self.lineEdit_patronymic, 2, 1, 1, 1)
        
        # Скидка
        self.label_discount = QtWidgets.QLabel("Скидка %:")
        self.gridLayout.addWidget(self.label_discount, 3, 0, 1, 1)
        self.spinBox_discount = QtWidgets.QSpinBox()
        self.spinBox_discount.setMinimum(0)
        self.spinBox_discount.setMaximum(100)
        self.gridLayout.addWidget(self.spinBox_discount, 3, 1, 1, 1)
        
        # ID (скрытое поле)
        self.lineEdit_id = QtWidgets.QLineEdit()
        self.lineEdit_id.setVisible(False)
        self.gridLayout.addWidget(self.lineEdit_id, 4, 0, 1, 1)
        
        # Кнопки
        self.buttonBox = QtWidgets.QDialogButtonBox()
        self.buttonBox.setOrientation(QtCore.Qt.Horizontal)
        self.buttonBox.setStandardButtons(QtWidgets.QDialogButtonBox.Cancel|QtWidgets.QDialogButtonBox.Ok)
        self.gridLayout.addWidget(self.buttonBox, 5, 0, 1, 2)

        self.retranslateUi(Dialog)
        self.buttonBox.accepted.connect(Dialog.accept)
        self.buttonBox.rejected.connect(Dialog.reject)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        self.label_surname.setText(_translate("Dialog", "Фамилия:"))
        self.label_name.setText(_translate("Dialog", "Имя:"))
        self.label_patronymic.setText(_translate("Dialog", "Отчество:"))
        self.label_discount.setText(_translate("Dialog", "Скидка %:"))
