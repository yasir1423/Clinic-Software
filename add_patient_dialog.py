# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'patient_dialog.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDialog, QGridLayout,
    QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QVBoxLayout, QWidget)
import resource_rc

class Ui_patient_dialog(object):
    def setupUi(self, patient_dialog):
        if not patient_dialog.objectName():
            patient_dialog.setObjectName(u"patient_dialog")
        patient_dialog.resize(384, 318)
        patient_dialog.setStyleSheet(u"background-color: rgb(255, 255, 255);")
        self.gridLayout = QGridLayout(patient_dialog)
        self.gridLayout.setObjectName(u"gridLayout")
        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label = QLabel(patient_dialog)
        self.label.setObjectName(u"label")
        self.label.setStyleSheet(u"font: 600 italic 20pt \"Segoe UI\";")

        self.verticalLayout.addWidget(self.label)

        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.label_2 = QLabel(patient_dialog)
        self.label_2.setObjectName(u"label_2")

        self.horizontalLayout_7.addWidget(self.label_2)

        self.patient_line_1 = QLineEdit(patient_dialog)
        self.patient_line_1.setObjectName(u"patient_line_1")
        self.patient_line_1.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_7.addWidget(self.patient_line_1)


        self.verticalLayout.addLayout(self.horizontalLayout_7)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.label_3 = QLabel(patient_dialog)
        self.label_3.setObjectName(u"label_3")

        self.horizontalLayout_6.addWidget(self.label_3)

        self.patient_line_2 = QLineEdit(patient_dialog)
        self.patient_line_2.setObjectName(u"patient_line_2")
        self.patient_line_2.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_6.addWidget(self.patient_line_2)


        self.verticalLayout.addLayout(self.horizontalLayout_6)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.label_7 = QLabel(patient_dialog)
        self.label_7.setObjectName(u"label_7")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_7.sizePolicy().hasHeightForWidth())
        self.label_7.setSizePolicy(sizePolicy)

        self.horizontalLayout_5.addWidget(self.label_7)

        self.patient_line_3 = QComboBox(patient_dialog)
        self.patient_line_3.addItem("")
        self.patient_line_3.addItem("")
        self.patient_line_3.addItem("")
        self.patient_line_3.addItem("")
        self.patient_line_3.setObjectName(u"patient_line_3")
        self.patient_line_3.setStyleSheet(u"background-color: rgb(0, 0, 0);\n"
"color: rgb(255, 255, 255);")

        self.horizontalLayout_5.addWidget(self.patient_line_3)


        self.verticalLayout.addLayout(self.horizontalLayout_5)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.label_6 = QLabel(patient_dialog)
        self.label_6.setObjectName(u"label_6")

        self.horizontalLayout_4.addWidget(self.label_6)

        self.patient_line_4 = QLineEdit(patient_dialog)
        self.patient_line_4.setObjectName(u"patient_line_4")
        self.patient_line_4.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_4.addWidget(self.patient_line_4)


        self.verticalLayout.addLayout(self.horizontalLayout_4)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.label_4 = QLabel(patient_dialog)
        self.label_4.setObjectName(u"label_4")

        self.horizontalLayout_3.addWidget(self.label_4)

        self.patient_line_5 = QLineEdit(patient_dialog)
        self.patient_line_5.setObjectName(u"patient_line_5")
        self.patient_line_5.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_3.addWidget(self.patient_line_5)


        self.verticalLayout.addLayout(self.horizontalLayout_3)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.label_8 = QLabel(patient_dialog)
        self.label_8.setObjectName(u"label_8")

        self.horizontalLayout_2.addWidget(self.label_8)

        self.patient_line_6 = QLineEdit(patient_dialog)
        self.patient_line_6.setObjectName(u"patient_line_6")
        self.patient_line_6.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_2.addWidget(self.patient_line_6)


        self.verticalLayout.addLayout(self.horizontalLayout_2)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label_5 = QLabel(patient_dialog)
        self.label_5.setObjectName(u"label_5")

        self.horizontalLayout.addWidget(self.label_5)

        self.patient_line_7 = QLineEdit(patient_dialog)
        self.patient_line_7.setObjectName(u"patient_line_7")
        self.patient_line_7.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout.addWidget(self.patient_line_7)


        self.verticalLayout.addLayout(self.horizontalLayout)


        self.verticalLayout_2.addLayout(self.verticalLayout)

        self.horizontalLayout_8 = QHBoxLayout()
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.save_patients_btn = QPushButton(patient_dialog)
        self.save_patients_btn.setObjectName(u"save_patients_btn")
        self.save_patients_btn.setStyleSheet(u"QPushButton { \n"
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
        self.save_patients_btn.setIconSize(QSize(20, 20))
        self.save_patients_btn.setCheckable(True)

        self.horizontalLayout_8.addWidget(self.save_patients_btn)

        self.cancel_patient_btn = QPushButton(patient_dialog)
        self.cancel_patient_btn.setObjectName(u"cancel_patient_btn")
        self.cancel_patient_btn.setStyleSheet(u"QPushButton { \n"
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
        self.cancel_patient_btn.setIconSize(QSize(20, 20))
        self.cancel_patient_btn.setCheckable(True)

        self.horizontalLayout_8.addWidget(self.cancel_patient_btn)


        self.verticalLayout_2.addLayout(self.horizontalLayout_8)


        self.gridLayout.addLayout(self.verticalLayout_2, 0, 0, 1, 1)


        self.retranslateUi(patient_dialog)

        QMetaObject.connectSlotsByName(patient_dialog)
    # setupUi

    def retranslateUi(self, patient_dialog):
        patient_dialog.setWindowTitle(QCoreApplication.translate("patient_dialog", u"Dialog", None))
        self.label.setText(QCoreApplication.translate("patient_dialog", u"Add a New Patient", None))
        self.label_2.setText(QCoreApplication.translate("patient_dialog", u"Name:", None))
        self.patient_line_1.setPlaceholderText("")
        self.label_3.setText(QCoreApplication.translate("patient_dialog", u"Patient_ID:", None))
        self.patient_line_2.setPlaceholderText("")
        self.label_7.setText(QCoreApplication.translate("patient_dialog", u"Gender:", None))
        self.patient_line_3.setItemText(0, QCoreApplication.translate("patient_dialog", u"Select Gender", None))
        self.patient_line_3.setItemText(1, QCoreApplication.translate("patient_dialog", u"Male", None))
        self.patient_line_3.setItemText(2, QCoreApplication.translate("patient_dialog", u"Female", None))
        self.patient_line_3.setItemText(3, QCoreApplication.translate("patient_dialog", u"No Idea", None))

        self.label_6.setText(QCoreApplication.translate("patient_dialog", u"Age:", None))
        self.patient_line_4.setPlaceholderText("")
        self.label_4.setText(QCoreApplication.translate("patient_dialog", u"Doctor:", None))
        self.patient_line_5.setPlaceholderText("")
        self.label_8.setText(QCoreApplication.translate("patient_dialog", u"Admit_Date:", None))
        self.patient_line_6.setPlaceholderText("")
        self.label_5.setText(QCoreApplication.translate("patient_dialog", u"Phone:", None))
        self.patient_line_7.setPlaceholderText("")
        self.save_patients_btn.setText(QCoreApplication.translate("patient_dialog", u"Save", None))
        self.cancel_patient_btn.setText(QCoreApplication.translate("patient_dialog", u"Cancel", None))
    # retranslateUi

