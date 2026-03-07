# -*- coding: utf-8 -*-

from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.resize(350, 200)
        Dialog.setWindowTitle("Авторизация")
        
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap("logo.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        Dialog.setWindowIcon(icon)
        
        self.gridLayout = QtWidgets.QGridLayout(Dialog)
        self.gridLayout.setObjectName("gridLayout")
        
        self.label_logo = QtWidgets.QLabel()
        self.label_logo.setMinimumSize(QtCore.QSize(50, 50))
        self.label_logo.setMaximumSize(QtCore.QSize(80, 80))
        logo_pixmap = QtGui.QPixmap("logo.png")
        if not logo_pixmap.isNull():
            self.label_logo.setPixmap(logo_pixmap)
        self.label_logo.setScaledContents(True)
        self.gridLayout.addWidget(self.label_logo, 0, 0, 2, 1, QtCore.Qt.AlignCenter)
        
        self.label = QtWidgets.QLabel("Логин:")
        self.gridLayout.addWidget(self.label, 0, 1, 1, 1)
        
        self.lineEdit = QtWidgets.QLineEdit()
        self.gridLayout.addWidget(self.lineEdit, 0, 2, 1, 1)
        
        self.label_2 = QtWidgets.QLabel("Пароль:")
        self.gridLayout.addWidget(self.label_2, 1, 1, 1, 1)
        
        self.lineEdit_2 = QtWidgets.QLineEdit()
        self.lineEdit_2.setEchoMode(QtWidgets.QLineEdit.Password)
        self.gridLayout.addWidget(self.lineEdit_2, 1, 2, 1, 1)
        
        self.buttonBox = QtWidgets.QDialogButtonBox()
        self.buttonBox.setOrientation(QtCore.Qt.Horizontal)
        self.buttonBox.setStandardButtons(QtWidgets.QDialogButtonBox.Cancel|QtWidgets.QDialogButtonBox.Ok)
        self.buttonBox.button(QtWidgets.QDialogButtonBox.Ok).setText("Войти")
        self.buttonBox.button(QtWidgets.QDialogButtonBox.Cancel).setText("Гость")
        self.gridLayout.addWidget(self.buttonBox, 2, 1, 1, 2)

        self.retranslateUi(Dialog)
        self.buttonBox.accepted.connect(Dialog.accept)
        self.buttonBox.rejected.connect(Dialog.reject)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        self.label.setText(_translate("Dialog", "Логин:"))
        self.label_2.setText(_translate("Dialog", "Пароль:"))


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Dialog = QtWidgets.QDialog()
    ui = Ui_Dialog()
    ui.setupUi(Dialog)
    Dialog.show()
    sys.exit(app.exec_())
