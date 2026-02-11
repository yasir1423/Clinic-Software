# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'payment_dialog.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QDialog, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QVBoxLayout, QWidget)

class Ui_payments_dialog(object):
    def setupUi(self, payments_dialog):
        if not payments_dialog.objectName():
            payments_dialog.setObjectName(u"payments_dialog")
        payments_dialog.resize(400, 300)
        payments_dialog.setStyleSheet(u"background-color: rgb(255, 255, 255);")
        self.verticalLayout_3 = QVBoxLayout(payments_dialog)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label = QLabel(payments_dialog)
        self.label.setObjectName(u"label")
        self.label.setStyleSheet(u"font: 600 italic 20pt \"Segoe UI\";")

        self.verticalLayout.addWidget(self.label)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.label_3 = QLabel(payments_dialog)
        self.label_3.setObjectName(u"label_3")

        self.horizontalLayout_2.addWidget(self.label_3)

        self.payment_line_1 = QLineEdit(payments_dialog)
        self.payment_line_1.setObjectName(u"payment_line_1")
        self.payment_line_1.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_2.addWidget(self.payment_line_1)


        self.verticalLayout.addLayout(self.horizontalLayout_2)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.label_2 = QLabel(payments_dialog)
        self.label_2.setObjectName(u"label_2")

        self.horizontalLayout_3.addWidget(self.label_2)

        self.payment_line_2 = QLineEdit(payments_dialog)
        self.payment_line_2.setObjectName(u"payment_line_2")
        self.payment_line_2.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_3.addWidget(self.payment_line_2)


        self.verticalLayout.addLayout(self.horizontalLayout_3)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.label_4 = QLabel(payments_dialog)
        self.label_4.setObjectName(u"label_4")

        self.horizontalLayout_4.addWidget(self.label_4)

        self.payment_line_3 = QLineEdit(payments_dialog)
        self.payment_line_3.setObjectName(u"payment_line_3")
        self.payment_line_3.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_4.addWidget(self.payment_line_3)


        self.verticalLayout.addLayout(self.horizontalLayout_4)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.label_5 = QLabel(payments_dialog)
        self.label_5.setObjectName(u"label_5")

        self.horizontalLayout_5.addWidget(self.label_5)

        self.payment_line_4 = QLineEdit(payments_dialog)
        self.payment_line_4.setObjectName(u"payment_line_4")
        self.payment_line_4.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_5.addWidget(self.payment_line_4)


        self.verticalLayout.addLayout(self.horizontalLayout_5)

        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.label_7 = QLabel(payments_dialog)
        self.label_7.setObjectName(u"label_7")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_7.sizePolicy().hasHeightForWidth())
        self.label_7.setSizePolicy(sizePolicy)

        self.horizontalLayout_7.addWidget(self.label_7)

        self.payment_line_5 = QComboBox(payments_dialog)
        self.payment_line_5.addItem("")
        self.payment_line_5.addItem("")
        self.payment_line_5.addItem("")
        self.payment_line_5.addItem("")
        self.payment_line_5.addItem("")
        self.payment_line_5.addItem("")
        self.payment_line_5.setObjectName(u"payment_line_5")
        self.payment_line_5.setStyleSheet(u"background-color: rgb(0, 0, 0);\n"
"color: rgb(255, 255, 255);")

        self.horizontalLayout_7.addWidget(self.payment_line_5)


        self.verticalLayout.addLayout(self.horizontalLayout_7)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label_6 = QLabel(payments_dialog)
        self.label_6.setObjectName(u"label_6")
        sizePolicy.setHeightForWidth(self.label_6.sizePolicy().hasHeightForWidth())
        self.label_6.setSizePolicy(sizePolicy)

        self.horizontalLayout.addWidget(self.label_6)

        self.payment_line_6 = QComboBox(payments_dialog)
        self.payment_line_6.addItem("")
        self.payment_line_6.addItem("")
        self.payment_line_6.addItem("")
        self.payment_line_6.setObjectName(u"payment_line_6")
        self.payment_line_6.setStyleSheet(u"background-color: rgb(0, 0, 0);\n"
"color: rgb(255, 255, 255);")

        self.horizontalLayout.addWidget(self.payment_line_6)


        self.verticalLayout.addLayout(self.horizontalLayout)


        self.verticalLayout_2.addLayout(self.verticalLayout)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.save_payment_btn = QPushButton(payments_dialog)
        self.save_payment_btn.setObjectName(u"save_payment_btn")
        self.save_payment_btn.setStyleSheet(u"QPushButton { \n"
"background-color: #2D89EF; \n"
"color: white; \n"
"border-radius: 8px; \n"
"padding: 8px 16px; \n"
"font-weight: bold; \n"
"} \n"
"QPushButton:hover { \n"
"background-color: #1E6FD9; \n"
"} \n"
"QPushButton:pressed { \n"
"background-color: #174EA6; \n"
"} ")
        self.save_payment_btn.setIconSize(QSize(20, 20))
        self.save_payment_btn.setCheckable(True)

        self.horizontalLayout_6.addWidget(self.save_payment_btn)

        self.cancel_payment_btn = QPushButton(payments_dialog)
        self.cancel_payment_btn.setObjectName(u"cancel_payment_btn")
        self.cancel_payment_btn.setStyleSheet(u"QPushButton { \n"
"background-color: black; \n"
"color: white; \n"
"border-radius: 8px; \n"
"padding: 8px 16px; \n"
"font-weight: bold; \n"
"} \n"
"QPushButton:hover { \n"
"background-color: #1E6FD9; \n"
"} \n"
"QPushButton:pressed { \n"
"background-color: #174EA6; \n"
"} ")
        self.cancel_payment_btn.setIconSize(QSize(20, 20))
        self.cancel_payment_btn.setCheckable(True)

        self.horizontalLayout_6.addWidget(self.cancel_payment_btn)


        self.verticalLayout_2.addLayout(self.horizontalLayout_6)


        self.verticalLayout_3.addLayout(self.verticalLayout_2)


        self.retranslateUi(payments_dialog)

        QMetaObject.connectSlotsByName(payments_dialog)
    # setupUi

    def retranslateUi(self, payments_dialog):
        payments_dialog.setWindowTitle(QCoreApplication.translate("payments_dialog", u"Dialog", None))
        self.label.setText(QCoreApplication.translate("payments_dialog", u"Add a New Payment", None))
        self.label_3.setText(QCoreApplication.translate("payments_dialog", u"Payment_ID:", None))
        self.payment_line_1.setPlaceholderText("")
        self.label_2.setText(QCoreApplication.translate("payments_dialog", u"Patient:", None))
        self.payment_line_2.setPlaceholderText("")
        self.label_4.setText(QCoreApplication.translate("payments_dialog", u"Patient_ID:", None))
        self.payment_line_3.setPlaceholderText("")
        self.label_5.setText(QCoreApplication.translate("payments_dialog", u"Amount:", None))
        self.payment_line_4.setPlaceholderText("")
        self.label_7.setText(QCoreApplication.translate("payments_dialog", u"Doctor:", None))
        self.payment_line_5.setItemText(0, QCoreApplication.translate("payments_dialog", u"Select Doctor For Appointment", None))
        self.payment_line_5.setItemText(1, QCoreApplication.translate("payments_dialog", u"Dr. Ijaz Ahmed", None))
        self.payment_line_5.setItemText(2, QCoreApplication.translate("payments_dialog", u"Dr. Noor khan", None))
        self.payment_line_5.setItemText(3, QCoreApplication.translate("payments_dialog", u"Dr. Reena Asghar ", None))
        self.payment_line_5.setItemText(4, QCoreApplication.translate("payments_dialog", u"Dr. Furqan Ali", None))
        self.payment_line_5.setItemText(5, QCoreApplication.translate("payments_dialog", u"Dr. Ahmed Khan", None))

        self.label_6.setText(QCoreApplication.translate("payments_dialog", u"Status:", None))
        self.payment_line_6.setItemText(0, QCoreApplication.translate("payments_dialog", u"Select Status", None))
        self.payment_line_6.setItemText(1, QCoreApplication.translate("payments_dialog", u"Paid", None))
        self.payment_line_6.setItemText(2, QCoreApplication.translate("payments_dialog", u"Pending", None))

        self.save_payment_btn.setText(QCoreApplication.translate("payments_dialog", u"Save", None))
        self.cancel_payment_btn.setText(QCoreApplication.translate("payments_dialog", u"Cancel", None))
    # retranslateUi

