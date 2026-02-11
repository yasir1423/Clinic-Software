# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'doctor_dialog.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QGridLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QVBoxLayout, QWidget)

class Ui_doctor_dialog(object):
    def setupUi(self, doctor_dialog):
        if not doctor_dialog.objectName():
            doctor_dialog.setObjectName(u"doctor_dialog")
        doctor_dialog.resize(400, 300)
        doctor_dialog.setStyleSheet(u"background-color: rgb(255, 255, 255);")
        self.gridLayout = QGridLayout(doctor_dialog)
        self.gridLayout.setObjectName(u"gridLayout")
        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label = QLabel(doctor_dialog)
        self.label.setObjectName(u"label")
        self.label.setStyleSheet(u"font: 600 italic 20pt \"Segoe UI\";")

        self.verticalLayout.addWidget(self.label)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label_6 = QLabel(doctor_dialog)
        self.label_6.setObjectName(u"label_6")

        self.horizontalLayout.addWidget(self.label_6)

        self.doctor_line_1 = QLineEdit(doctor_dialog)
        self.doctor_line_1.setObjectName(u"doctor_line_1")
        self.doctor_line_1.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout.addWidget(self.doctor_line_1)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.label_2 = QLabel(doctor_dialog)
        self.label_2.setObjectName(u"label_2")

        self.horizontalLayout_2.addWidget(self.label_2)

        self.doctor_line_2 = QLineEdit(doctor_dialog)
        self.doctor_line_2.setObjectName(u"doctor_line_2")
        self.doctor_line_2.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_2.addWidget(self.doctor_line_2)


        self.verticalLayout.addLayout(self.horizontalLayout_2)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.label_3 = QLabel(doctor_dialog)
        self.label_3.setObjectName(u"label_3")

        self.horizontalLayout_3.addWidget(self.label_3)

        self.doctor_line_3 = QLineEdit(doctor_dialog)
        self.doctor_line_3.setObjectName(u"doctor_line_3")
        self.doctor_line_3.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_3.addWidget(self.doctor_line_3)


        self.verticalLayout.addLayout(self.horizontalLayout_3)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.label_4 = QLabel(doctor_dialog)
        self.label_4.setObjectName(u"label_4")

        self.horizontalLayout_4.addWidget(self.label_4)

        self.doctor_line_4 = QLineEdit(doctor_dialog)
        self.doctor_line_4.setObjectName(u"doctor_line_4")
        self.doctor_line_4.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_4.addWidget(self.doctor_line_4)


        self.verticalLayout.addLayout(self.horizontalLayout_4)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.label_5 = QLabel(doctor_dialog)
        self.label_5.setObjectName(u"label_5")

        self.horizontalLayout_5.addWidget(self.label_5)

        self.doctor_line_5 = QLineEdit(doctor_dialog)
        self.doctor_line_5.setObjectName(u"doctor_line_5")
        self.doctor_line_5.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_5.addWidget(self.doctor_line_5)


        self.verticalLayout.addLayout(self.horizontalLayout_5)


        self.verticalLayout_2.addLayout(self.verticalLayout)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.save_doctor_btn = QPushButton(doctor_dialog)
        self.save_doctor_btn.setObjectName(u"save_doctor_btn")
        self.save_doctor_btn.setStyleSheet(u"QPushButton { \n"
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
        self.save_doctor_btn.setIconSize(QSize(20, 20))
        self.save_doctor_btn.setCheckable(True)

        self.horizontalLayout_6.addWidget(self.save_doctor_btn)

        self.cancel_doctor_btn = QPushButton(doctor_dialog)
        self.cancel_doctor_btn.setObjectName(u"cancel_doctor_btn")
        self.cancel_doctor_btn.setStyleSheet(u"QPushButton { \n"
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
        self.cancel_doctor_btn.setIconSize(QSize(20, 20))
        self.cancel_doctor_btn.setCheckable(True)

        self.horizontalLayout_6.addWidget(self.cancel_doctor_btn)


        self.verticalLayout_2.addLayout(self.horizontalLayout_6)


        self.gridLayout.addLayout(self.verticalLayout_2, 0, 0, 1, 1)


        self.retranslateUi(doctor_dialog)

        QMetaObject.connectSlotsByName(doctor_dialog)
    # setupUi

    def retranslateUi(self, doctor_dialog):
        doctor_dialog.setWindowTitle(QCoreApplication.translate("doctor_dialog", u"Dialog", None))
        self.label.setText(QCoreApplication.translate("doctor_dialog", u"Add a New Doctor", None))
        self.label_6.setText(QCoreApplication.translate("doctor_dialog", u"Name:", None))
        self.doctor_line_1.setPlaceholderText("")
        self.label_2.setText(QCoreApplication.translate("doctor_dialog", u"Education:", None))
        self.doctor_line_2.setPlaceholderText("")
        self.label_3.setText(QCoreApplication.translate("doctor_dialog", u"Specialization:", None))
        self.doctor_line_3.setPlaceholderText("")
        self.label_4.setText(QCoreApplication.translate("doctor_dialog", u"Schedule:", None))
        self.doctor_line_4.setPlaceholderText("")
        self.label_5.setText(QCoreApplication.translate("doctor_dialog", u"Clinic Timing:", None))
        self.doctor_line_5.setPlaceholderText("")
        self.save_doctor_btn.setText(QCoreApplication.translate("doctor_dialog", u"Save", None))
        self.cancel_doctor_btn.setText(QCoreApplication.translate("doctor_dialog", u"Cancel", None))
    # retranslateUi

