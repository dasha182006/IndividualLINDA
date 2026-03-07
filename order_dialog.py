# -*- coding: utf-8 -*-

from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_OrderDialog(object):
    def setupUi(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.resize(350, 250)
        Dialog.setWindowTitle("Заказ")
        
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap("logo.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        Dialog.setWindowIcon(icon)
        
        self.gridLayout = QtWidgets.QGridLayout(Dialog)
        self.gridLayout.setObjectName("gridLayout")
        
        # Клиент
        self.label_client = QtWidgets.QLabel("Клиент:")
        self.gridLayout.addWidget(self.label_client, 0, 0, 1, 1)
        self.comboBox_client = QtWidgets.QComboBox()
        self.gridLayout.addWidget(self.comboBox_client, 0, 1, 1, 1)
        
        # Гарнитур
        self.label_furniture = QtWidgets.QLabel("Гарнитур:")
        self.gridLayout.addWidget(self.label_furniture, 1, 0, 1, 1)
        self.comboBox_furniture = QtWidgets.QComboBox()
        self.gridLayout.addWidget(self.comboBox_furniture, 1, 1, 1, 1)
        
        # ID (скрытое поле)
        self.lineEdit_id = QtWidgets.QLineEdit()
        self.lineEdit_id.setVisible(False)
        self.gridLayout.addWidget(self.lineEdit_id, 2, 0, 1, 1)
        
        # Кнопки
        self.buttonBox = QtWidgets.QDialogButtonBox()
        self.buttonBox.setOrientation(QtCore.Qt.Horizontal)
        self.buttonBox.setStandardButtons(QtWidgets.QDialogButtonBox.Cancel|QtWidgets.QDialogButtonBox.Ok)
        self.gridLayout.addWidget(self.buttonBox, 3, 0, 1, 2)

        self.retranslateUi(Dialog)
        self.buttonBox.accepted.connect(Dialog.accept)
        self.buttonBox.rejected.connect(Dialog.reject)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        self.label_client.setText(_translate("Dialog", "Клиент:"))
        self.label_furniture.setText(_translate("Dialog", "Гарнитур:"))
