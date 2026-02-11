# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'report_dialog.ui'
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

class Ui_report_dialog(object):
    def setupUi(self, report_dialog):
        if not report_dialog.objectName():
            report_dialog.setObjectName(u"report_dialog")
        report_dialog.resize(400, 300)
        report_dialog.setStyleSheet(u"background-color: rgb(255, 255, 255);")
        self.verticalLayout_3 = QVBoxLayout(report_dialog)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label = QLabel(report_dialog)
        self.label.setObjectName(u"label")
        self.label.setStyleSheet(u"font: 600 italic 20pt \"Segoe UI\";")

        self.verticalLayout.addWidget(self.label)

        self.horizontalLayout_8 = QHBoxLayout()
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.label_8 = QLabel(report_dialog)
        self.label_8.setObjectName(u"label_8")

        self.horizontalLayout_8.addWidget(self.label_8)

        self.report_line_1 = QLineEdit(report_dialog)
        self.report_line_1.setObjectName(u"report_line_1")
        self.report_line_1.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_8.addWidget(self.report_line_1)


        self.verticalLayout.addLayout(self.horizontalLayout_8)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label_2 = QLabel(report_dialog)
        self.label_2.setObjectName(u"label_2")

        self.horizontalLayout.addWidget(self.label_2)

        self.report_line_2 = QLineEdit(report_dialog)
        self.report_line_2.setObjectName(u"report_line_2")
        self.report_line_2.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout.addWidget(self.report_line_2)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.label_3 = QLabel(report_dialog)
        self.label_3.setObjectName(u"label_3")

        self.horizontalLayout_2.addWidget(self.label_3)

        self.report_line_3 = QLineEdit(report_dialog)
        self.report_line_3.setObjectName(u"report_line_3")
        self.report_line_3.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_2.addWidget(self.report_line_3)


        self.verticalLayout.addLayout(self.horizontalLayout_2)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.label_4 = QLabel(report_dialog)
        self.label_4.setObjectName(u"label_4")

        self.horizontalLayout_3.addWidget(self.label_4)

        self.report_line_4 = QLineEdit(report_dialog)
        self.report_line_4.setObjectName(u"report_line_4")
        self.report_line_4.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_3.addWidget(self.report_line_4)


        self.verticalLayout.addLayout(self.horizontalLayout_3)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.label_5 = QLabel(report_dialog)
        self.label_5.setObjectName(u"label_5")

        self.horizontalLayout_4.addWidget(self.label_5)

        self.report_line_5 = QLineEdit(report_dialog)
        self.report_line_5.setObjectName(u"report_line_5")
        self.report_line_5.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_4.addWidget(self.report_line_5)


        self.verticalLayout.addLayout(self.horizontalLayout_4)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.label_6 = QLabel(report_dialog)
        self.label_6.setObjectName(u"label_6")

        self.horizontalLayout_5.addWidget(self.label_6)

        self.report_line_6 = QLineEdit(report_dialog)
        self.report_line_6.setObjectName(u"report_line_6")
        self.report_line_6.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_5.addWidget(self.report_line_6)


        self.verticalLayout.addLayout(self.horizontalLayout_5)

        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.label_7 = QLabel(report_dialog)
        self.label_7.setObjectName(u"label_7")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_7.sizePolicy().hasHeightForWidth())
        self.label_7.setSizePolicy(sizePolicy)

        self.horizontalLayout_7.addWidget(self.label_7)

        self.report_line_7 = QComboBox(report_dialog)
        self.report_line_7.addItem("")
        self.report_line_7.addItem("")
        self.report_line_7.addItem("")
        self.report_line_7.addItem("")
        self.report_line_7.addItem("")
        self.report_line_7.setObjectName(u"report_line_7")
        self.report_line_7.setStyleSheet(u"color: rgb(255, 255, 255);\n"
"background-color: rgb(0, 0, 0);")

        self.horizontalLayout_7.addWidget(self.report_line_7)


        self.verticalLayout.addLayout(self.horizontalLayout_7)


        self.verticalLayout_2.addLayout(self.verticalLayout)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.save_report_btn = QPushButton(report_dialog)
        self.save_report_btn.setObjectName(u"save_report_btn")
        self.save_report_btn.setStyleSheet(u"QPushButton { \n"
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
        self.save_report_btn.setIconSize(QSize(20, 20))
        self.save_report_btn.setCheckable(True)

        self.horizontalLayout_6.addWidget(self.save_report_btn)

        self.cancel_cancel_btn = QPushButton(report_dialog)
        self.cancel_cancel_btn.setObjectName(u"cancel_cancel_btn")
        self.cancel_cancel_btn.setStyleSheet(u"QPushButton { \n"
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
        self.cancel_cancel_btn.setIconSize(QSize(20, 20))
        self.cancel_cancel_btn.setCheckable(True)

        self.horizontalLayout_6.addWidget(self.cancel_cancel_btn)


        self.verticalLayout_2.addLayout(self.horizontalLayout_6)


        self.verticalLayout_3.addLayout(self.verticalLayout_2)


        self.retranslateUi(report_dialog)

        QMetaObject.connectSlotsByName(report_dialog)
    # setupUi

    def retranslateUi(self, report_dialog):
        report_dialog.setWindowTitle(QCoreApplication.translate("report_dialog", u"Dialog", None))
        self.label.setText(QCoreApplication.translate("report_dialog", u"Add a New Report", None))
        self.label_8.setText(QCoreApplication.translate("report_dialog", u"Report_ID:", None))
        self.report_line_1.setPlaceholderText("")
        self.label_2.setText(QCoreApplication.translate("report_dialog", u"Patient:", None))
        self.report_line_2.setPlaceholderText("")
        self.label_3.setText(QCoreApplication.translate("report_dialog", u"Disease:", None))
        self.report_line_3.setPlaceholderText("")
        self.label_4.setText(QCoreApplication.translate("report_dialog", u"Admit_Date:", None))
        self.report_line_4.setPlaceholderText("")
        self.label_5.setText(QCoreApplication.translate("report_dialog", u"History:", None))
        self.report_line_5.setPlaceholderText("")
        self.label_6.setText(QCoreApplication.translate("report_dialog", u"Medicines:", None))
        self.report_line_6.setPlaceholderText("")
        self.label_7.setText(QCoreApplication.translate("report_dialog", u"Final_Result:", None))
        self.report_line_7.setItemText(0, QCoreApplication.translate("report_dialog", u"Select Final Result", None))
        self.report_line_7.setItemText(1, QCoreApplication.translate("report_dialog", u"Almost OK", None))
        self.report_line_7.setItemText(2, QCoreApplication.translate("report_dialog", u"Getting Better", None))
        self.report_line_7.setItemText(3, QCoreApplication.translate("report_dialog", u"No Idea", None))
        self.report_line_7.setItemText(4, QCoreApplication.translate("report_dialog", u"Getting Worse", None))

        self.save_report_btn.setText(QCoreApplication.translate("report_dialog", u"Save", None))
        self.cancel_cancel_btn.setText(QCoreApplication.translate("report_dialog", u"Cancel", None))
    # retranslateUi

