# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'appointment_dialog.ui'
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

class Ui_appointment_dialog(object):
    def setupUi(self, appointment_dialog):
        if not appointment_dialog.objectName():
            appointment_dialog.setObjectName(u"appointment_dialog")
        appointment_dialog.resize(400, 300)
        appointment_dialog.setStyleSheet(u"background-color: rgb(255, 255, 255);")
        self.verticalLayout_3 = QVBoxLayout(appointment_dialog)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label = QLabel(appointment_dialog)
        self.label.setObjectName(u"label")
        self.label.setStyleSheet(u"font: 600 italic 20pt \"Segoe UI\";")

        self.verticalLayout.addWidget(self.label)

        self.horizontalLayout_8 = QHBoxLayout()
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.label_8 = QLabel(appointment_dialog)
        self.label_8.setObjectName(u"label_8")

        self.horizontalLayout_8.addWidget(self.label_8)

        self.appointment_line_1 = QLineEdit(appointment_dialog)
        self.appointment_line_1.setObjectName(u"appointment_line_1")
        self.appointment_line_1.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_8.addWidget(self.appointment_line_1)


        self.verticalLayout.addLayout(self.horizontalLayout_8)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label_3 = QLabel(appointment_dialog)
        self.label_3.setObjectName(u"label_3")

        self.horizontalLayout.addWidget(self.label_3)

        self.appointment_line_2 = QLineEdit(appointment_dialog)
        self.appointment_line_2.setObjectName(u"appointment_line_2")
        self.appointment_line_2.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout.addWidget(self.appointment_line_2)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.label_5 = QLabel(appointment_dialog)
        self.label_5.setObjectName(u"label_5")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_5.sizePolicy().hasHeightForWidth())
        self.label_5.setSizePolicy(sizePolicy)

        self.horizontalLayout_5.addWidget(self.label_5)

        self.appointment_line_3 = QComboBox(appointment_dialog)
        self.appointment_line_3.addItem("")
        self.appointment_line_3.addItem("")
        self.appointment_line_3.addItem("")
        self.appointment_line_3.addItem("")
        self.appointment_line_3.addItem("")
        self.appointment_line_3.addItem("")
        self.appointment_line_3.setObjectName(u"appointment_line_3")
        self.appointment_line_3.setStyleSheet(u"background-color: rgb(0, 0, 0);\n"
"color: rgb(255, 255, 255);")

        self.horizontalLayout_5.addWidget(self.appointment_line_3)


        self.verticalLayout.addLayout(self.horizontalLayout_5)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.label_2 = QLabel(appointment_dialog)
        self.label_2.setObjectName(u"label_2")

        self.horizontalLayout_2.addWidget(self.label_2)

        self.appointment_line_4 = QLineEdit(appointment_dialog)
        self.appointment_line_4.setObjectName(u"appointment_line_4")
        self.appointment_line_4.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_2.addWidget(self.appointment_line_4)


        self.verticalLayout.addLayout(self.horizontalLayout_2)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.label_4 = QLabel(appointment_dialog)
        self.label_4.setObjectName(u"label_4")

        self.horizontalLayout_3.addWidget(self.label_4)

        self.appointment_line_5 = QLineEdit(appointment_dialog)
        self.appointment_line_5.setObjectName(u"appointment_line_5")
        self.appointment_line_5.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_3.addWidget(self.appointment_line_5)


        self.verticalLayout.addLayout(self.horizontalLayout_3)

        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.label_6 = QLabel(appointment_dialog)
        self.label_6.setObjectName(u"label_6")
        sizePolicy.setHeightForWidth(self.label_6.sizePolicy().hasHeightForWidth())
        self.label_6.setSizePolicy(sizePolicy)

        self.horizontalLayout_7.addWidget(self.label_6)

        self.appointment_line_6 = QComboBox(appointment_dialog)
        self.appointment_line_6.addItem("")
        self.appointment_line_6.addItem("")
        self.appointment_line_6.addItem("")
        self.appointment_line_6.addItem("")
        self.appointment_line_6.addItem("")
        self.appointment_line_6.addItem("")
        self.appointment_line_6.setObjectName(u"appointment_line_6")
        self.appointment_line_6.setStyleSheet(u"background-color: rgb(0, 0, 0);\n"
"color: rgb(255, 255, 255);")

        self.horizontalLayout_7.addWidget(self.appointment_line_6)


        self.verticalLayout.addLayout(self.horizontalLayout_7)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.label_7 = QLabel(appointment_dialog)
        self.label_7.setObjectName(u"label_7")

        self.horizontalLayout_4.addWidget(self.label_7)

        self.appointment_line_7 = QLineEdit(appointment_dialog)
        self.appointment_line_7.setObjectName(u"appointment_line_7")
        self.appointment_line_7.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_4.addWidget(self.appointment_line_7)


        self.verticalLayout.addLayout(self.horizontalLayout_4)


        self.verticalLayout_2.addLayout(self.verticalLayout)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.save_appointment_btn = QPushButton(appointment_dialog)
        self.save_appointment_btn.setObjectName(u"save_appointment_btn")
        self.save_appointment_btn.setStyleSheet(u"QPushButton { \n"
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
        self.save_appointment_btn.setIconSize(QSize(20, 20))
        self.save_appointment_btn.setCheckable(True)

        self.horizontalLayout_6.addWidget(self.save_appointment_btn)

        self.cancel_appointment_btn = QPushButton(appointment_dialog)
        self.cancel_appointment_btn.setObjectName(u"cancel_appointment_btn")
        self.cancel_appointment_btn.setStyleSheet(u"QPushButton { \n"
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
        self.cancel_appointment_btn.setIconSize(QSize(20, 20))
        self.cancel_appointment_btn.setCheckable(True)

        self.horizontalLayout_6.addWidget(self.cancel_appointment_btn)


        self.verticalLayout_2.addLayout(self.horizontalLayout_6)


        self.verticalLayout_3.addLayout(self.verticalLayout_2)


        self.retranslateUi(appointment_dialog)

        QMetaObject.connectSlotsByName(appointment_dialog)
    # setupUi

    def retranslateUi(self, appointment_dialog):
        appointment_dialog.setWindowTitle(QCoreApplication.translate("appointment_dialog", u"Dialog", None))
        self.label.setText(QCoreApplication.translate("appointment_dialog", u"Add a New Appointment", None))
        self.label_8.setText(QCoreApplication.translate("appointment_dialog", u"Appointment_ID:", None))
        self.appointment_line_1.setPlaceholderText("")
        self.label_3.setText(QCoreApplication.translate("appointment_dialog", u"Patient:", None))
        self.appointment_line_2.setPlaceholderText("")
        self.label_5.setText(QCoreApplication.translate("appointment_dialog", u"Doctor:", None))
        self.appointment_line_3.setItemText(0, QCoreApplication.translate("appointment_dialog", u"Select Doctor For Appointment", None))
        self.appointment_line_3.setItemText(1, QCoreApplication.translate("appointment_dialog", u"Dr. Ijaz Ahmed", None))
        self.appointment_line_3.setItemText(2, QCoreApplication.translate("appointment_dialog", u"Dr. Noor khan", None))
        self.appointment_line_3.setItemText(3, QCoreApplication.translate("appointment_dialog", u"Dr. Reena Asghar ", None))
        self.appointment_line_3.setItemText(4, QCoreApplication.translate("appointment_dialog", u"Dr. Furqan Ali", None))
        self.appointment_line_3.setItemText(5, QCoreApplication.translate("appointment_dialog", u"Dr. Ahmed Khan", None))

        self.label_2.setText(QCoreApplication.translate("appointment_dialog", u"Time:", None))
        self.appointment_line_4.setPlaceholderText("")
        self.label_4.setText(QCoreApplication.translate("appointment_dialog", u"Date:", None))
        self.appointment_line_5.setPlaceholderText("")
        self.label_6.setText(QCoreApplication.translate("appointment_dialog", u"Status:", None))
        self.appointment_line_6.setItemText(0, QCoreApplication.translate("appointment_dialog", u"Select Appointment Status", None))
        self.appointment_line_6.setItemText(1, QCoreApplication.translate("appointment_dialog", u"Scheduled", None))
        self.appointment_line_6.setItemText(2, QCoreApplication.translate("appointment_dialog", u"Completed", None))
        self.appointment_line_6.setItemText(3, QCoreApplication.translate("appointment_dialog", u"Cancelled", None))
        self.appointment_line_6.setItemText(4, QCoreApplication.translate("appointment_dialog", u"No Show", None))
        self.appointment_line_6.setItemText(5, QCoreApplication.translate("appointment_dialog", u"ReScheduled", None))

        self.label_7.setText(QCoreApplication.translate("appointment_dialog", u"Phone:", None))
        self.appointment_line_7.setPlaceholderText("")
        self.save_appointment_btn.setText(QCoreApplication.translate("appointment_dialog", u"Save", None))
        self.cancel_appointment_btn.setText(QCoreApplication.translate("appointment_dialog", u"Cancel", None))
    # retranslateUi

