# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'window.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QFrame, QGridLayout,
    QHBoxLayout, QHeaderView, QLabel, QLineEdit,
    QMainWindow, QPushButton, QSizePolicy, QSpacerItem,
    QStackedWidget, QStatusBar, QTableView, QVBoxLayout,
    QWidget)
import resource_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(848, 600)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.widget = QWidget(self.centralwidget)
        self.widget.setObjectName(u"widget")
        self.widget.setStyleSheet(u"background-color: rgb(0, 85, 127);")
        self.verticalLayout_2 = QVBoxLayout(self.widget)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.label = QLabel(self.widget)
        self.label.setObjectName(u"label")
        self.label.setMaximumSize(QSize(50, 50))
        self.label.setPixmap(QPixmap(u":/images/hospital.png"))
        self.label.setScaledContents(True)

        self.verticalLayout_2.addWidget(self.label)

        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.dashboard_btn_1 = QPushButton(self.widget)
        self.dashboard_btn_1.setObjectName(u"dashboard_btn_1")
        self.dashboard_btn_1.setStyleSheet(u"QPushButton { \n"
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
        icon = QIcon()
        icon.addFile(u":/images/menu (2).png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.dashboard_btn_1.setIcon(icon)
        self.dashboard_btn_1.setIconSize(QSize(35, 35))
        self.dashboard_btn_1.setCheckable(True)

        self.verticalLayout.addWidget(self.dashboard_btn_1)

        self.patients_btn_1 = QPushButton(self.widget)
        self.patients_btn_1.setObjectName(u"patients_btn_1")
        self.patients_btn_1.setStyleSheet(u"QPushButton { \n"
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
        icon1 = QIcon()
        icon1.addFile(u":/images/hospitalisation.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.patients_btn_1.setIcon(icon1)
        self.patients_btn_1.setIconSize(QSize(35, 35))
        self.patients_btn_1.setCheckable(True)

        self.verticalLayout.addWidget(self.patients_btn_1)

        self.doctors_btn_1 = QPushButton(self.widget)
        self.doctors_btn_1.setObjectName(u"doctors_btn_1")
        self.doctors_btn_1.setStyleSheet(u"QPushButton { \n"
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
        icon2 = QIcon()
        icon2.addFile(u":/images/medical-team.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.doctors_btn_1.setIcon(icon2)
        self.doctors_btn_1.setIconSize(QSize(35, 35))
        self.doctors_btn_1.setCheckable(True)

        self.verticalLayout.addWidget(self.doctors_btn_1)

        self.appointments_btn_1 = QPushButton(self.widget)
        self.appointments_btn_1.setObjectName(u"appointments_btn_1")
        self.appointments_btn_1.setStyleSheet(u"QPushButton { \n"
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
        icon3 = QIcon()
        icon3.addFile(u":/images/medical.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.appointments_btn_1.setIcon(icon3)
        self.appointments_btn_1.setIconSize(QSize(35, 35))
        self.appointments_btn_1.setCheckable(True)

        self.verticalLayout.addWidget(self.appointments_btn_1)

        self.reports_btn_1 = QPushButton(self.widget)
        self.reports_btn_1.setObjectName(u"reports_btn_1")
        self.reports_btn_1.setStyleSheet(u"QPushButton { \n"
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
        icon4 = QIcon()
        icon4.addFile(u":/images/clinical.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.reports_btn_1.setIcon(icon4)
        self.reports_btn_1.setIconSize(QSize(35, 35))
        self.reports_btn_1.setCheckable(True)

        self.verticalLayout.addWidget(self.reports_btn_1)

        self.payments_btn_1 = QPushButton(self.widget)
        self.payments_btn_1.setObjectName(u"payments_btn_1")
        self.payments_btn_1.setStyleSheet(u"QPushButton { \n"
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
        icon5 = QIcon()
        icon5.addFile(u":/images/card-payment_9475924.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.payments_btn_1.setIcon(icon5)
        self.payments_btn_1.setIconSize(QSize(35, 35))
        self.payments_btn_1.setCheckable(True)

        self.verticalLayout.addWidget(self.payments_btn_1)


        self.verticalLayout_2.addLayout(self.verticalLayout)

        self.verticalSpacer = QSpacerItem(20, 83, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer)

        self.pushButton_13 = QPushButton(self.widget)
        self.pushButton_13.setObjectName(u"pushButton_13")
        self.pushButton_13.setStyleSheet(u"QPushButton { \n"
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
        icon6 = QIcon()
        icon6.addFile(u":/images/user-logout.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_13.setIcon(icon6)
        self.pushButton_13.setIconSize(QSize(35, 35))
        self.pushButton_13.setCheckable(True)

        self.verticalLayout_2.addWidget(self.pushButton_13)


        self.gridLayout.addWidget(self.widget, 0, 0, 2, 1)

        self.widget_2 = QWidget(self.centralwidget)
        self.widget_2.setObjectName(u"widget_2")
        self.widget_2.setStyleSheet(u"background-color: rgb(0, 85, 127);")
        self.verticalLayout_4 = QVBoxLayout(self.widget_2)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setSpacing(6)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(-1, -1, 0, 0)
        self.label_2 = QLabel(self.widget_2)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setMaximumSize(QSize(65, 65))
        self.label_2.setPixmap(QPixmap(u":/images/hospital.png"))
        self.label_2.setScaledContents(True)

        self.horizontalLayout.addWidget(self.label_2)

        self.label_3 = QLabel(self.widget_2)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setStyleSheet(u"\n"
"font: 600 italic 16pt \"Segoe UI\";")

        self.horizontalLayout.addWidget(self.label_3)


        self.verticalLayout_4.addLayout(self.horizontalLayout)

        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.dashboard_btn_2 = QPushButton(self.widget_2)
        self.dashboard_btn_2.setObjectName(u"dashboard_btn_2")
        self.dashboard_btn_2.setStyleSheet(u"QPushButton { \n"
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
        self.dashboard_btn_2.setIcon(icon)
        self.dashboard_btn_2.setCheckable(True)

        self.verticalLayout_3.addWidget(self.dashboard_btn_2)

        self.patients_btn_2 = QPushButton(self.widget_2)
        self.patients_btn_2.setObjectName(u"patients_btn_2")
        self.patients_btn_2.setStyleSheet(u"QPushButton { \n"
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
        self.patients_btn_2.setIcon(icon1)
        self.patients_btn_2.setIconSize(QSize(20, 20))
        self.patients_btn_2.setCheckable(True)

        self.verticalLayout_3.addWidget(self.patients_btn_2)

        self.doctors_btn_2 = QPushButton(self.widget_2)
        self.doctors_btn_2.setObjectName(u"doctors_btn_2")
        self.doctors_btn_2.setStyleSheet(u"QPushButton { \n"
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
        self.doctors_btn_2.setIcon(icon2)
        self.doctors_btn_2.setIconSize(QSize(20, 20))
        self.doctors_btn_2.setCheckable(True)

        self.verticalLayout_3.addWidget(self.doctors_btn_2)

        self.appointments_btn_2 = QPushButton(self.widget_2)
        self.appointments_btn_2.setObjectName(u"appointments_btn_2")
        self.appointments_btn_2.setStyleSheet(u"QPushButton { \n"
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
        self.appointments_btn_2.setIcon(icon3)
        self.appointments_btn_2.setIconSize(QSize(20, 20))
        self.appointments_btn_2.setCheckable(True)

        self.verticalLayout_3.addWidget(self.appointments_btn_2)

        self.reports_btn_2 = QPushButton(self.widget_2)
        self.reports_btn_2.setObjectName(u"reports_btn_2")
        self.reports_btn_2.setStyleSheet(u"QPushButton { \n"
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
        self.reports_btn_2.setIcon(icon4)
        self.reports_btn_2.setIconSize(QSize(20, 20))
        self.reports_btn_2.setCheckable(True)

        self.verticalLayout_3.addWidget(self.reports_btn_2)

        self.payments_btn_2 = QPushButton(self.widget_2)
        self.payments_btn_2.setObjectName(u"payments_btn_2")
        self.payments_btn_2.setStyleSheet(u"QPushButton { \n"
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
        self.payments_btn_2.setIcon(icon5)
        self.payments_btn_2.setIconSize(QSize(20, 20))
        self.payments_btn_2.setCheckable(True)

        self.verticalLayout_3.addWidget(self.payments_btn_2)


        self.verticalLayout_4.addLayout(self.verticalLayout_3)

        self.verticalSpacer_2 = QSpacerItem(20, 175, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_4.addItem(self.verticalSpacer_2)

        self.pushButton_14 = QPushButton(self.widget_2)
        self.pushButton_14.setObjectName(u"pushButton_14")
        self.pushButton_14.setStyleSheet(u"QPushButton { \n"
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
        self.pushButton_14.setIcon(icon6)
        self.pushButton_14.setIconSize(QSize(20, 20))
        self.pushButton_14.setCheckable(True)

        self.verticalLayout_4.addWidget(self.pushButton_14)


        self.gridLayout.addWidget(self.widget_2, 0, 1, 2, 1)

        self.widget_3 = QWidget(self.centralwidget)
        self.widget_3.setObjectName(u"widget_3")
        self.widget_3.setStyleSheet(u"background-color: rgb(0, 85, 127);")
        self.horizontalLayout_3 = QHBoxLayout(self.widget_3)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.dashboard_btn_3 = QPushButton(self.widget_3)
        self.dashboard_btn_3.setObjectName(u"dashboard_btn_3")
        self.dashboard_btn_3.setStyleSheet(u"QPushButton { \n"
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
        icon7 = QIcon()
        icon7.addFile(u":/images/menu-bar.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.dashboard_btn_3.setIcon(icon7)
        self.dashboard_btn_3.setIconSize(QSize(35, 35))
        self.dashboard_btn_3.setCheckable(True)

        self.horizontalLayout_2.addWidget(self.dashboard_btn_3)

        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setSpacing(0)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.label_4 = QLabel(self.widget_3)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setStyleSheet(u"font: 600 italic 12pt \"Segoe UI\";")

        self.verticalLayout_5.addWidget(self.label_4)

        self.label_5 = QLabel(self.widget_3)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setStyleSheet(u"font: 350 italic 10pt \"Segoe UI\";")

        self.verticalLayout_5.addWidget(self.label_5)


        self.horizontalLayout_2.addLayout(self.verticalLayout_5)


        self.horizontalLayout_3.addLayout(self.horizontalLayout_2)

        self.search_line = QLineEdit(self.widget_3)
        self.search_line.setObjectName(u"search_line")
        self.search_line.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_3.addWidget(self.search_line)


        self.gridLayout.addWidget(self.widget_3, 0, 2, 1, 1)

        self.widget_4 = QWidget(self.centralwidget)
        self.widget_4.setObjectName(u"widget_4")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.widget_4.sizePolicy().hasHeightForWidth())
        self.widget_4.setSizePolicy(sizePolicy)
        self.widget_4.setStyleSheet(u"background-color: rgb(0, 85, 127);")
        self.verticalLayout_6 = QVBoxLayout(self.widget_4)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.stackedWidget = QStackedWidget(self.widget_4)
        self.stackedWidget.setObjectName(u"stackedWidget")
        sizePolicy.setHeightForWidth(self.stackedWidget.sizePolicy().hasHeightForWidth())
        self.stackedWidget.setSizePolicy(sizePolicy)
        self.page = QWidget()
        self.page.setObjectName(u"page")
        self.verticalLayout_11 = QVBoxLayout(self.page)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.verticalLayout_10 = QVBoxLayout()
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.frame = QFrame(self.page)
        self.frame.setObjectName(u"frame")
        self.frame.setStyleSheet(u"QFrame{\n"
"	color: rgb(255, 255, 255);\n"
"	background-color: rgb(0, 85, 127);\n"
"border-radius: 5px;\n"
"}")
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_7 = QVBoxLayout(self.frame)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.label_6 = QLabel(self.frame)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setMaximumSize(QSize(65, 65))
        self.label_6.setPixmap(QPixmap(u":/images/hospitalisation.png"))
        self.label_6.setScaledContents(True)

        self.verticalLayout_7.addWidget(self.label_6)

        self.patients_label = QLabel(self.frame)
        self.patients_label.setObjectName(u"patients_label")
        self.patients_label.setStyleSheet(u"font: 48pt \"Segoe UI\";")

        self.verticalLayout_7.addWidget(self.patients_label)

        self.label_8 = QLabel(self.frame)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setStyleSheet(u"font: 600 italic 16pt \"Segoe UI\";")

        self.verticalLayout_7.addWidget(self.label_8)


        self.horizontalLayout_4.addWidget(self.frame)

        self.frame_2 = QFrame(self.page)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setStyleSheet(u"QFrame{\n"
"	color: rgb(255, 255, 255);\n"
"	background-color: rgb(0, 85, 127);\n"
"border-radius: 5px;\n"
"}")
        self.frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_8 = QVBoxLayout(self.frame_2)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.label_9 = QLabel(self.frame_2)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setMaximumSize(QSize(65, 65))
        self.label_9.setPixmap(QPixmap(u":/images/examination.png"))
        self.label_9.setScaledContents(True)

        self.verticalLayout_8.addWidget(self.label_9)

        self.appointments_label = QLabel(self.frame_2)
        self.appointments_label.setObjectName(u"appointments_label")
        self.appointments_label.setStyleSheet(u"font: 48pt \"Segoe UI\";")

        self.verticalLayout_8.addWidget(self.appointments_label)

        self.label_11 = QLabel(self.frame_2)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setStyleSheet(u"font: 600 italic 16pt \"Segoe UI\";")

        self.verticalLayout_8.addWidget(self.label_11)


        self.horizontalLayout_4.addWidget(self.frame_2)

        self.frame_4 = QFrame(self.page)
        self.frame_4.setObjectName(u"frame_4")
        self.frame_4.setStyleSheet(u"QFrame{\n"
"	color: rgb(255, 255, 255);\n"
"	background-color: rgb(0, 85, 127);\n"
"border-radius: 5px;\n"
"}")
        self.frame_4.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_4.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_9 = QVBoxLayout(self.frame_4)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.label_12 = QLabel(self.frame_4)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setMaximumSize(QSize(65, 65))
        self.label_12.setPixmap(QPixmap(u":/images/doctor.png"))
        self.label_12.setScaledContents(True)

        self.verticalLayout_9.addWidget(self.label_12)

        self.doctors_label = QLabel(self.frame_4)
        self.doctors_label.setObjectName(u"doctors_label")
        self.doctors_label.setStyleSheet(u"font: 48pt \"Segoe UI\";")

        self.verticalLayout_9.addWidget(self.doctors_label)

        self.label_14 = QLabel(self.frame_4)
        self.label_14.setObjectName(u"label_14")
        self.label_14.setStyleSheet(u"font: 600 italic 16pt \"Segoe UI\";")

        self.verticalLayout_9.addWidget(self.label_14)


        self.horizontalLayout_4.addWidget(self.frame_4)


        self.verticalLayout_10.addLayout(self.horizontalLayout_4)

        self.horizontalLayout_15 = QHBoxLayout()
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.label_7 = QLabel(self.page)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setStyleSheet(u"font: 600 italic 20pt \"Segoe UI\";\n"
"color: rgb(255, 255, 255);")

        self.horizontalLayout_15.addWidget(self.label_7)

        self.horizontalSpacer_2 = QSpacerItem(108, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_15.addItem(self.horizontalSpacer_2)

        self.show_appoinyment_btn = QPushButton(self.page)
        self.show_appoinyment_btn.setObjectName(u"show_appoinyment_btn")
        self.show_appoinyment_btn.setStyleSheet(u"QPushButton { \n"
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
        icon8 = QIcon()
        icon8.addFile(u":/images/Basic_Ui_(9).jpg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.show_appoinyment_btn.setIcon(icon8)
        self.show_appoinyment_btn.setIconSize(QSize(20, 20))
        self.show_appoinyment_btn.setCheckable(True)

        self.horizontalLayout_15.addWidget(self.show_appoinyment_btn)


        self.verticalLayout_10.addLayout(self.horizontalLayout_15)

        self.dashboard_table = QTableView(self.page)
        self.dashboard_table.setObjectName(u"dashboard_table")
        self.dashboard_table.setStyleSheet(u"color: rgb(0, 0, 0);\n"
"background-color: rgb(0, 85, 127);")
        self.dashboard_table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.dashboard_table.setAlternatingRowColors(True)
        self.dashboard_table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.dashboard_table.setSortingEnabled(True)

        self.verticalLayout_10.addWidget(self.dashboard_table)


        self.verticalLayout_11.addLayout(self.verticalLayout_10)

        self.stackedWidget.addWidget(self.page)
        self.page_2 = QWidget()
        self.page_2.setObjectName(u"page_2")
        self.verticalLayout_15 = QVBoxLayout(self.page_2)
        self.verticalLayout_15.setObjectName(u"verticalLayout_15")
        self.verticalLayout_14 = QVBoxLayout()
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.verticalLayout_13 = QVBoxLayout()
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.patients_search_line = QLineEdit(self.page_2)
        self.patients_search_line.setObjectName(u"patients_search_line")
        self.patients_search_line.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.verticalLayout_13.addWidget(self.patients_search_line)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.label_10 = QLabel(self.page_2)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setStyleSheet(u"font: 700 italic 16pt \"Segoe UI\";")

        self.horizontalLayout_5.addWidget(self.label_10)

        self.patients_label_2 = QLabel(self.page_2)
        self.patients_label_2.setObjectName(u"patients_label_2")
        self.patients_label_2.setStyleSheet(u"font: 700 italic 16pt \"Segoe UI\";")

        self.horizontalLayout_5.addWidget(self.patients_label_2)


        self.horizontalLayout_6.addLayout(self.horizontalLayout_5)

        self.horizontalSpacer = QSpacerItem(178, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_6.addItem(self.horizontalSpacer)

        self.pushButton = QPushButton(self.page_2)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setStyleSheet(u"QPushButton { \n"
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
        icon9 = QIcon()
        icon9.addFile(u":/images/vecteezy_an-open-eye-icon-isolated_55810413.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton.setIcon(icon9)
        self.pushButton.setIconSize(QSize(20, 20))

        self.horizontalLayout_6.addWidget(self.pushButton)

        self.add_new_patient_btn = QPushButton(self.page_2)
        self.add_new_patient_btn.setObjectName(u"add_new_patient_btn")
        self.add_new_patient_btn.setStyleSheet(u"QPushButton { \n"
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
        icon10 = QIcon()
        icon10.addFile(u":/images/remove (1).png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.add_new_patient_btn.setIcon(icon10)
        self.add_new_patient_btn.setIconSize(QSize(20, 20))
        self.add_new_patient_btn.setCheckable(True)

        self.horizontalLayout_6.addWidget(self.add_new_patient_btn)


        self.verticalLayout_13.addLayout(self.horizontalLayout_6)


        self.verticalLayout_14.addLayout(self.verticalLayout_13)

        self.patients_table = QTableView(self.page_2)
        self.patients_table.setObjectName(u"patients_table")
        self.patients_table.setStyleSheet(u"background-color: rgb(0, 85, 127);\n"
"color: rgb(0, 0, 0);")
        self.patients_table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.patients_table.setAlternatingRowColors(True)
        self.patients_table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.patients_table.setSortingEnabled(True)

        self.verticalLayout_14.addWidget(self.patients_table)


        self.verticalLayout_15.addLayout(self.verticalLayout_14)

        self.stackedWidget.addWidget(self.page_2)
        self.page_3 = QWidget()
        self.page_3.setObjectName(u"page_3")
        self.verticalLayout_18 = QVBoxLayout(self.page_3)
        self.verticalLayout_18.setObjectName(u"verticalLayout_18")
        self.verticalLayout_17 = QVBoxLayout()
        self.verticalLayout_17.setObjectName(u"verticalLayout_17")
        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.label_26 = QLabel(self.page_3)
        self.label_26.setObjectName(u"label_26")
        self.label_26.setMaximumSize(QSize(200, 200))
        self.label_26.setStyleSheet(u"QLabel{\n"
"border: 1px solid #ccc;\n"
"border-radius: 15px;\n"
"}")
        self.label_26.setPixmap(QPixmap(u":/images/doctor.png"))
        self.label_26.setScaledContents(True)

        self.horizontalLayout_7.addWidget(self.label_26)

        self.verticalLayout_16 = QVBoxLayout()
        self.verticalLayout_16.setObjectName(u"verticalLayout_16")
        self.horizontalLayout_21 = QHBoxLayout()
        self.horizontalLayout_21.setObjectName(u"horizontalLayout_21")
        self.label_31 = QLabel(self.page_3)
        self.label_31.setObjectName(u"label_31")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.label_31.sizePolicy().hasHeightForWidth())
        self.label_31.setSizePolicy(sizePolicy1)
        self.label_31.setStyleSheet(u"font: 700 italic 16pt \"Segoe UI\";")

        self.horizontalLayout_21.addWidget(self.label_31)

        self.name_label_15 = QLabel(self.page_3)
        self.name_label_15.setObjectName(u"name_label_15")
        self.name_label_15.setStyleSheet(u"font: italic 16pt \"Segoe UI\";")

        self.horizontalLayout_21.addWidget(self.name_label_15)


        self.verticalLayout_16.addLayout(self.horizontalLayout_21)

        self.horizontalLayout_17 = QHBoxLayout()
        self.horizontalLayout_17.setObjectName(u"horizontalLayout_17")
        self.label_27 = QLabel(self.page_3)
        self.label_27.setObjectName(u"label_27")
        sizePolicy1.setHeightForWidth(self.label_27.sizePolicy().hasHeightForWidth())
        self.label_27.setSizePolicy(sizePolicy1)
        self.label_27.setStyleSheet(u"font: 700 italic 16pt \"Segoe UI\";")

        self.horizontalLayout_17.addWidget(self.label_27)

        self.name_label_11 = QLabel(self.page_3)
        self.name_label_11.setObjectName(u"name_label_11")
        self.name_label_11.setStyleSheet(u"font: italic 16pt \"Segoe UI\";")

        self.horizontalLayout_17.addWidget(self.name_label_11)


        self.verticalLayout_16.addLayout(self.horizontalLayout_17)

        self.horizontalLayout_18 = QHBoxLayout()
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.label_28 = QLabel(self.page_3)
        self.label_28.setObjectName(u"label_28")
        sizePolicy1.setHeightForWidth(self.label_28.sizePolicy().hasHeightForWidth())
        self.label_28.setSizePolicy(sizePolicy1)
        self.label_28.setStyleSheet(u"font: 700 italic 16pt \"Segoe UI\";")

        self.horizontalLayout_18.addWidget(self.label_28)

        self.name_label_12 = QLabel(self.page_3)
        self.name_label_12.setObjectName(u"name_label_12")
        self.name_label_12.setStyleSheet(u"font: italic 16pt \"Segoe UI\";")

        self.horizontalLayout_18.addWidget(self.name_label_12)


        self.verticalLayout_16.addLayout(self.horizontalLayout_18)

        self.horizontalLayout_19 = QHBoxLayout()
        self.horizontalLayout_19.setObjectName(u"horizontalLayout_19")
        self.label_29 = QLabel(self.page_3)
        self.label_29.setObjectName(u"label_29")
        sizePolicy1.setHeightForWidth(self.label_29.sizePolicy().hasHeightForWidth())
        self.label_29.setSizePolicy(sizePolicy1)
        self.label_29.setStyleSheet(u"font: 700 italic 16pt \"Segoe UI\";")

        self.horizontalLayout_19.addWidget(self.label_29)

        self.name_label_13 = QLabel(self.page_3)
        self.name_label_13.setObjectName(u"name_label_13")
        self.name_label_13.setStyleSheet(u"font: italic 16pt \"Segoe UI\";")

        self.horizontalLayout_19.addWidget(self.name_label_13)


        self.verticalLayout_16.addLayout(self.horizontalLayout_19)

        self.horizontalLayout_20 = QHBoxLayout()
        self.horizontalLayout_20.setObjectName(u"horizontalLayout_20")
        self.label_30 = QLabel(self.page_3)
        self.label_30.setObjectName(u"label_30")
        sizePolicy1.setHeightForWidth(self.label_30.sizePolicy().hasHeightForWidth())
        self.label_30.setSizePolicy(sizePolicy1)
        self.label_30.setStyleSheet(u"font: 700 italic 16pt \"Segoe UI\";")

        self.horizontalLayout_20.addWidget(self.label_30)

        self.name_label_14 = QLabel(self.page_3)
        self.name_label_14.setObjectName(u"name_label_14")
        self.name_label_14.setStyleSheet(u"font: italic 16pt \"Segoe UI\";")

        self.horizontalLayout_20.addWidget(self.name_label_14)


        self.verticalLayout_16.addLayout(self.horizontalLayout_20)


        self.horizontalLayout_7.addLayout(self.verticalLayout_16)


        self.verticalLayout_17.addLayout(self.horizontalLayout_7)

        self.horizontalLayout_8 = QHBoxLayout()
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.add_doctor_btn = QPushButton(self.page_3)
        self.add_doctor_btn.setObjectName(u"add_doctor_btn")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.add_doctor_btn.sizePolicy().hasHeightForWidth())
        self.add_doctor_btn.setSizePolicy(sizePolicy2)
        self.add_doctor_btn.setStyleSheet(u"QPushButton { \n"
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
        icon11 = QIcon()
        icon11.addFile(u":/images/plus (1).png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.add_doctor_btn.setIcon(icon11)
        self.add_doctor_btn.setIconSize(QSize(20, 20))
        self.add_doctor_btn.setCheckable(True)

        self.horizontalLayout_8.addWidget(self.add_doctor_btn)

        self.view_doctors_btn = QPushButton(self.page_3)
        self.view_doctors_btn.setObjectName(u"view_doctors_btn")
        sizePolicy2.setHeightForWidth(self.view_doctors_btn.sizePolicy().hasHeightForWidth())
        self.view_doctors_btn.setSizePolicy(sizePolicy2)
        self.view_doctors_btn.setStyleSheet(u"QPushButton { \n"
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
        self.view_doctors_btn.setIcon(icon2)
        self.view_doctors_btn.setIconSize(QSize(20, 20))
        self.view_doctors_btn.setCheckable(True)

        self.horizontalLayout_8.addWidget(self.view_doctors_btn)

        self.remove_doctor_btn = QPushButton(self.page_3)
        self.remove_doctor_btn.setObjectName(u"remove_doctor_btn")
        sizePolicy2.setHeightForWidth(self.remove_doctor_btn.sizePolicy().hasHeightForWidth())
        self.remove_doctor_btn.setSizePolicy(sizePolicy2)
        self.remove_doctor_btn.setStyleSheet(u"QPushButton { \n"
"color: white; \n"
"border-radius: 8px; \n"
"padding: 8px 16px; \n"
"font-weight: bold; \n"
"} \n"
"QPushButton:hover { \n"
"background-color: red; \n"
"} \n"
"QPushButton:pressed { \n"
"background-color: #174EA6; \n"
"} ")
        icon12 = QIcon()
        icon12.addFile(u":/images/remove-user.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.remove_doctor_btn.setIcon(icon12)
        self.remove_doctor_btn.setIconSize(QSize(20, 20))
        self.remove_doctor_btn.setCheckable(True)

        self.horizontalLayout_8.addWidget(self.remove_doctor_btn)


        self.verticalLayout_17.addLayout(self.horizontalLayout_8)

        self.doctor_table = QTableView(self.page_3)
        self.doctor_table.setObjectName(u"doctor_table")
        self.doctor_table.setStyleSheet(u"color: rgb(0, 0, 0);\n"
"background-color: rgb(0, 85, 127);")
        self.doctor_table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.doctor_table.setSortingEnabled(True)

        self.verticalLayout_17.addWidget(self.doctor_table)


        self.verticalLayout_18.addLayout(self.verticalLayout_17)

        self.stackedWidget.addWidget(self.page_3)
        self.page_4 = QWidget()
        self.page_4.setObjectName(u"page_4")
        self.verticalLayout_21 = QVBoxLayout(self.page_4)
        self.verticalLayout_21.setObjectName(u"verticalLayout_21")
        self.verticalLayout_20 = QVBoxLayout()
        self.verticalLayout_20.setObjectName(u"verticalLayout_20")
        self.verticalLayout_19 = QVBoxLayout()
        self.verticalLayout_19.setObjectName(u"verticalLayout_19")
        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.label_16 = QLabel(self.page_4)
        self.label_16.setObjectName(u"label_16")
        self.label_16.setMaximumSize(QSize(75, 75))
        self.label_16.setPixmap(QPixmap(u":/images/online-appointment.png"))
        self.label_16.setScaledContents(True)

        self.horizontalLayout_9.addWidget(self.label_16)

        self.label_13 = QLabel(self.page_4)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setStyleSheet(u"font: 600 italic 20pt \"Segoe UI\";")

        self.horizontalLayout_9.addWidget(self.label_13)


        self.verticalLayout_19.addLayout(self.horizontalLayout_9)

        self.label_15 = QLabel(self.page_4)
        self.label_15.setObjectName(u"label_15")
        self.label_15.setStyleSheet(u"font: 350 italic 14pt \"Segoe UI\";")

        self.verticalLayout_19.addWidget(self.label_15)


        self.verticalLayout_20.addLayout(self.verticalLayout_19)

        self.horizontalLayout_10 = QHBoxLayout()
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.add_appointment_btn = QPushButton(self.page_4)
        self.add_appointment_btn.setObjectName(u"add_appointment_btn")
        sizePolicy2.setHeightForWidth(self.add_appointment_btn.sizePolicy().hasHeightForWidth())
        self.add_appointment_btn.setSizePolicy(sizePolicy2)
        self.add_appointment_btn.setStyleSheet(u"QPushButton { \n"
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
        icon13 = QIcon()
        icon13.addFile(u":/images/add student.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.add_appointment_btn.setIcon(icon13)
        self.add_appointment_btn.setIconSize(QSize(20, 20))
        self.add_appointment_btn.setCheckable(True)

        self.horizontalLayout_10.addWidget(self.add_appointment_btn)

        self.view_appointments_btn = QPushButton(self.page_4)
        self.view_appointments_btn.setObjectName(u"view_appointments_btn")
        sizePolicy2.setHeightForWidth(self.view_appointments_btn.sizePolicy().hasHeightForWidth())
        self.view_appointments_btn.setSizePolicy(sizePolicy2)
        self.view_appointments_btn.setStyleSheet(u"QPushButton { \n"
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
        icon14 = QIcon()
        icon14.addFile(u":/images/vecteezy_eye-3d-rendering-icon-illustration_28203822.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.view_appointments_btn.setIcon(icon14)
        self.view_appointments_btn.setIconSize(QSize(20, 20))
        self.view_appointments_btn.setCheckable(True)

        self.horizontalLayout_10.addWidget(self.view_appointments_btn)

        self.remove_appointment_btn = QPushButton(self.page_4)
        self.remove_appointment_btn.setObjectName(u"remove_appointment_btn")
        sizePolicy2.setHeightForWidth(self.remove_appointment_btn.sizePolicy().hasHeightForWidth())
        self.remove_appointment_btn.setSizePolicy(sizePolicy2)
        self.remove_appointment_btn.setStyleSheet(u"QPushButton { \n"
"color: white; \n"
"border-radius: 8px; \n"
"padding: 8px 16px; \n"
"font-weight: bold; \n"
"} \n"
"QPushButton:hover { \n"
"background-color: red; \n"
"} \n"
"QPushButton:pressed { \n"
"background-color: #174EA6; \n"
"} ")
        icon15 = QIcon()
        icon15.addFile(u":/images/delete.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.remove_appointment_btn.setIcon(icon15)
        self.remove_appointment_btn.setIconSize(QSize(20, 20))
        self.remove_appointment_btn.setCheckable(True)

        self.horizontalLayout_10.addWidget(self.remove_appointment_btn)


        self.verticalLayout_20.addLayout(self.horizontalLayout_10)

        self.reports_table_search_2 = QLineEdit(self.page_4)
        self.reports_table_search_2.setObjectName(u"reports_table_search_2")
        self.reports_table_search_2.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.verticalLayout_20.addWidget(self.reports_table_search_2)

        self.appointments_table = QTableView(self.page_4)
        self.appointments_table.setObjectName(u"appointments_table")
        self.appointments_table.setStyleSheet(u"color: rgb(0, 0, 0);\n"
"background-color: rgb(0, 85, 127);")
        self.appointments_table.setAlternatingRowColors(True)
        self.appointments_table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.appointments_table.setSortingEnabled(True)

        self.verticalLayout_20.addWidget(self.appointments_table)


        self.verticalLayout_21.addLayout(self.verticalLayout_20)

        self.stackedWidget.addWidget(self.page_4)
        self.page_5 = QWidget()
        self.page_5.setObjectName(u"page_5")
        self.verticalLayout_24 = QVBoxLayout(self.page_5)
        self.verticalLayout_24.setObjectName(u"verticalLayout_24")
        self.verticalLayout_23 = QVBoxLayout()
        self.verticalLayout_23.setObjectName(u"verticalLayout_23")
        self.verticalLayout_22 = QVBoxLayout()
        self.verticalLayout_22.setObjectName(u"verticalLayout_22")
        self.horizontalLayout_11 = QHBoxLayout()
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.label_17 = QLabel(self.page_5)
        self.label_17.setObjectName(u"label_17")
        self.label_17.setMaximumSize(QSize(75, 75))
        self.label_17.setPixmap(QPixmap(u":/images/search.png"))
        self.label_17.setScaledContents(True)

        self.horizontalLayout_11.addWidget(self.label_17)

        self.label_18 = QLabel(self.page_5)
        self.label_18.setObjectName(u"label_18")
        self.label_18.setStyleSheet(u"font: 600 italic 20pt \"Segoe UI\";")

        self.horizontalLayout_11.addWidget(self.label_18)


        self.verticalLayout_22.addLayout(self.horizontalLayout_11)

        self.label_19 = QLabel(self.page_5)
        self.label_19.setObjectName(u"label_19")
        self.label_19.setStyleSheet(u"font: 350 italic 14pt \"Segoe UI\";")

        self.verticalLayout_22.addWidget(self.label_19)


        self.verticalLayout_23.addLayout(self.verticalLayout_22)

        self.horizontalLayout_12 = QHBoxLayout()
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.add_reportt_btn = QPushButton(self.page_5)
        self.add_reportt_btn.setObjectName(u"add_reportt_btn")
        sizePolicy2.setHeightForWidth(self.add_reportt_btn.sizePolicy().hasHeightForWidth())
        self.add_reportt_btn.setSizePolicy(sizePolicy2)
        self.add_reportt_btn.setStyleSheet(u"QPushButton { \n"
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
        self.add_reportt_btn.setIcon(icon11)
        self.add_reportt_btn.setIconSize(QSize(20, 20))
        self.add_reportt_btn.setCheckable(True)

        self.horizontalLayout_12.addWidget(self.add_reportt_btn)

        self.view_reports_btn = QPushButton(self.page_5)
        self.view_reports_btn.setObjectName(u"view_reports_btn")
        sizePolicy2.setHeightForWidth(self.view_reports_btn.sizePolicy().hasHeightForWidth())
        self.view_reports_btn.setSizePolicy(sizePolicy2)
        self.view_reports_btn.setStyleSheet(u"QPushButton { \n"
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
        self.view_reports_btn.setIcon(icon8)
        self.view_reports_btn.setIconSize(QSize(20, 20))
        self.view_reports_btn.setCheckable(True)

        self.horizontalLayout_12.addWidget(self.view_reports_btn)

        self.remove_report_btn = QPushButton(self.page_5)
        self.remove_report_btn.setObjectName(u"remove_report_btn")
        sizePolicy2.setHeightForWidth(self.remove_report_btn.sizePolicy().hasHeightForWidth())
        self.remove_report_btn.setSizePolicy(sizePolicy2)
        self.remove_report_btn.setStyleSheet(u"QPushButton { \n"
"color: white; \n"
"border-radius: 8px; \n"
"padding: 8px 16px; \n"
"font-weight: bold; \n"
"} \n"
"QPushButton:hover { \n"
"background-color: red; \n"
"} \n"
"QPushButton:pressed { \n"
"background-color: #174EA6; \n"
"} ")
        self.remove_report_btn.setIcon(icon12)
        self.remove_report_btn.setIconSize(QSize(20, 20))
        self.remove_report_btn.setCheckable(True)

        self.horizontalLayout_12.addWidget(self.remove_report_btn)


        self.verticalLayout_23.addLayout(self.horizontalLayout_12)

        self.reports_table_search = QLineEdit(self.page_5)
        self.reports_table_search.setObjectName(u"reports_table_search")
        self.reports_table_search.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.verticalLayout_23.addWidget(self.reports_table_search)

        self.reports_table = QTableView(self.page_5)
        self.reports_table.setObjectName(u"reports_table")
        self.reports_table.setStyleSheet(u"color: rgb(0, 0, 0);\n"
"background-color: rgb(0, 85, 127);")
        self.reports_table.setAlternatingRowColors(True)
        self.reports_table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.reports_table.setSortingEnabled(True)

        self.verticalLayout_23.addWidget(self.reports_table)


        self.verticalLayout_24.addLayout(self.verticalLayout_23)

        self.stackedWidget.addWidget(self.page_5)
        self.page_6 = QWidget()
        self.page_6.setObjectName(u"page_6")
        self.verticalLayout_27 = QVBoxLayout(self.page_6)
        self.verticalLayout_27.setObjectName(u"verticalLayout_27")
        self.verticalLayout_26 = QVBoxLayout()
        self.verticalLayout_26.setObjectName(u"verticalLayout_26")
        self.verticalLayout_25 = QVBoxLayout()
        self.verticalLayout_25.setObjectName(u"verticalLayout_25")
        self.horizontalLayout_13 = QHBoxLayout()
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.label_20 = QLabel(self.page_6)
        self.label_20.setObjectName(u"label_20")
        self.label_20.setMaximumSize(QSize(75, 75))
        self.label_20.setPixmap(QPixmap(u":/images/card-payment_9475594.png"))
        self.label_20.setScaledContents(True)

        self.horizontalLayout_13.addWidget(self.label_20)

        self.label_21 = QLabel(self.page_6)
        self.label_21.setObjectName(u"label_21")
        self.label_21.setStyleSheet(u"font: 600 italic 20pt \"Segoe UI\";")

        self.horizontalLayout_13.addWidget(self.label_21)


        self.verticalLayout_25.addLayout(self.horizontalLayout_13)

        self.label_22 = QLabel(self.page_6)
        self.label_22.setObjectName(u"label_22")
        self.label_22.setStyleSheet(u"font: 350 italic 14pt \"Segoe UI\";")

        self.verticalLayout_25.addWidget(self.label_22)


        self.verticalLayout_26.addLayout(self.verticalLayout_25)

        self.horizontalLayout_14 = QHBoxLayout()
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.add_payment_btn = QPushButton(self.page_6)
        self.add_payment_btn.setObjectName(u"add_payment_btn")
        sizePolicy2.setHeightForWidth(self.add_payment_btn.sizePolicy().hasHeightForWidth())
        self.add_payment_btn.setSizePolicy(sizePolicy2)
        self.add_payment_btn.setStyleSheet(u"QPushButton { \n"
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
        self.add_payment_btn.setIcon(icon10)
        self.add_payment_btn.setIconSize(QSize(20, 20))
        self.add_payment_btn.setCheckable(True)

        self.horizontalLayout_14.addWidget(self.add_payment_btn)

        self.view_payments_btn = QPushButton(self.page_6)
        self.view_payments_btn.setObjectName(u"view_payments_btn")
        sizePolicy2.setHeightForWidth(self.view_payments_btn.sizePolicy().hasHeightForWidth())
        self.view_payments_btn.setSizePolicy(sizePolicy2)
        self.view_payments_btn.setStyleSheet(u"QPushButton { \n"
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
        self.view_payments_btn.setIcon(icon9)
        self.view_payments_btn.setIconSize(QSize(20, 20))
        self.view_payments_btn.setCheckable(True)

        self.horizontalLayout_14.addWidget(self.view_payments_btn)

        self.remove_payment_btn = QPushButton(self.page_6)
        self.remove_payment_btn.setObjectName(u"remove_payment_btn")
        sizePolicy2.setHeightForWidth(self.remove_payment_btn.sizePolicy().hasHeightForWidth())
        self.remove_payment_btn.setSizePolicy(sizePolicy2)
        self.remove_payment_btn.setStyleSheet(u"QPushButton { \n"
"color: white; \n"
"border-radius: 8px; \n"
"padding: 8px 16px; \n"
"font-weight: bold; \n"
"} \n"
"QPushButton:hover { \n"
"background-color: red; \n"
"} \n"
"QPushButton:pressed { \n"
"background-color: #174EA6; \n"
"} ")
        self.remove_payment_btn.setIcon(icon15)
        self.remove_payment_btn.setIconSize(QSize(20, 20))
        self.remove_payment_btn.setCheckable(True)

        self.horizontalLayout_14.addWidget(self.remove_payment_btn)


        self.verticalLayout_26.addLayout(self.horizontalLayout_14)

        self.reports_table_search_3 = QLineEdit(self.page_6)
        self.reports_table_search_3.setObjectName(u"reports_table_search_3")
        self.reports_table_search_3.setStyleSheet(u"QLineEdit{\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.verticalLayout_26.addWidget(self.reports_table_search_3)

        self.reports_table_2 = QTableView(self.page_6)
        self.reports_table_2.setObjectName(u"reports_table_2")
        self.reports_table_2.setStyleSheet(u"color: rgb(0, 0, 0);\n"
"background-color: rgb(0, 85, 127);")
        self.reports_table_2.setAlternatingRowColors(True)
        self.reports_table_2.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.reports_table_2.setSortingEnabled(True)

        self.verticalLayout_26.addWidget(self.reports_table_2)


        self.verticalLayout_27.addLayout(self.verticalLayout_26)

        self.stackedWidget.addWidget(self.page_6)

        self.verticalLayout_6.addWidget(self.stackedWidget)


        self.gridLayout.addWidget(self.widget_4, 1, 2, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        self.dashboard_btn_3.toggled.connect(self.widget.setHidden)
        self.dashboard_btn_3.toggled.connect(self.widget_2.setVisible)
        self.dashboard_btn_2.toggled.connect(self.dashboard_btn_1.setChecked)
        self.dashboard_btn_1.toggled.connect(self.dashboard_btn_2.setChecked)
        self.patients_btn_2.toggled.connect(self.patients_btn_1.setChecked)
        self.patients_btn_1.toggled.connect(self.patients_btn_2.setChecked)
        self.doctors_btn_2.toggled.connect(self.doctors_btn_1.setChecked)
        self.doctors_btn_1.toggled.connect(self.doctors_btn_2.setChecked)
        self.appointments_btn_2.toggled.connect(self.appointments_btn_1.setChecked)
        self.appointments_btn_1.toggled.connect(self.appointments_btn_2.setChecked)
        self.reports_btn_2.toggled.connect(self.reports_btn_1.setChecked)
        self.reports_btn_1.toggled.connect(self.reports_btn_2.setChecked)
        self.payments_btn_2.toggled.connect(self.payments_btn_1.setChecked)
        self.payments_btn_1.toggled.connect(self.payments_btn_2.setChecked)
        self.pushButton_14.toggled.connect(MainWindow.close)
        self.pushButton_13.toggled.connect(MainWindow.close)

        self.stackedWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label.setText("")
        self.dashboard_btn_1.setText("")
        self.patients_btn_1.setText("")
        self.doctors_btn_1.setText("")
        self.appointments_btn_1.setText("")
        self.reports_btn_1.setText("")
        self.payments_btn_1.setText("")
        self.pushButton_13.setText("")
        self.label_2.setText("")
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Clinic", None))
        self.dashboard_btn_2.setText(QCoreApplication.translate("MainWindow", u"Dashboard", None))
        self.patients_btn_2.setText(QCoreApplication.translate("MainWindow", u"Patients", None))
        self.doctors_btn_2.setText(QCoreApplication.translate("MainWindow", u"Doctors", None))
        self.appointments_btn_2.setText(QCoreApplication.translate("MainWindow", u"Appointments", None))
        self.reports_btn_2.setText(QCoreApplication.translate("MainWindow", u"Reports", None))
        self.payments_btn_2.setText(QCoreApplication.translate("MainWindow", u"Payments", None))
        self.pushButton_14.setText(QCoreApplication.translate("MainWindow", u"Log out", None))
        self.dashboard_btn_3.setText("")
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"Hello, Yasir", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Welcome to your clinic", None))
        self.search_line.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Search here", None))
        self.label_6.setText("")
        self.patients_label.setText(QCoreApplication.translate("MainWindow", u"06", None))
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"Total Patients", None))
        self.label_9.setText("")
        self.appointments_label.setText(QCoreApplication.translate("MainWindow", u"06", None))
        self.label_11.setText(QCoreApplication.translate("MainWindow", u"Appointments", None))
        self.label_12.setText("")
        self.doctors_label.setText(QCoreApplication.translate("MainWindow", u"06", None))
        self.label_14.setText(QCoreApplication.translate("MainWindow", u"Doctors", None))
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"Today's Appointments", None))
        self.show_appoinyment_btn.setText(QCoreApplication.translate("MainWindow", u"Show", None))
        self.patients_search_line.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Search Patients here using Patients_ID", None))
        self.label_10.setText(QCoreApplication.translate("MainWindow", u"All Patients:", None))
        self.patients_label_2.setText(QCoreApplication.translate("MainWindow", u"05", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"View Patients", None))
        self.add_new_patient_btn.setText(QCoreApplication.translate("MainWindow", u"Add New Patient", None))
        self.label_26.setText("")
        self.label_31.setText(QCoreApplication.translate("MainWindow", u"Name:", None))
        self.name_label_15.setText(QCoreApplication.translate("MainWindow", u"Rana Ijaz", None))
        self.label_27.setText(QCoreApplication.translate("MainWindow", u"Education:", None))
        self.name_label_11.setText(QCoreApplication.translate("MainWindow", u"MBBS, FCPS", None))
        self.label_28.setText(QCoreApplication.translate("MainWindow", u"Specialization:", None))
        self.name_label_12.setText(QCoreApplication.translate("MainWindow", u"Cardialogist", None))
        self.label_29.setText(QCoreApplication.translate("MainWindow", u"Schedule:", None))
        self.name_label_13.setText(QCoreApplication.translate("MainWindow", u"Monday to Friday", None))
        self.label_30.setText(QCoreApplication.translate("MainWindow", u"Clinic Timing:", None))
        self.name_label_14.setText(QCoreApplication.translate("MainWindow", u"8:00pm to 10:00pm", None))
        self.add_doctor_btn.setText(QCoreApplication.translate("MainWindow", u"Add Doctor", None))
        self.view_doctors_btn.setText(QCoreApplication.translate("MainWindow", u"View Doctors", None))
        self.remove_doctor_btn.setText(QCoreApplication.translate("MainWindow", u"Remove Doctor", None))
        self.label_16.setText("")
        self.label_13.setText(QCoreApplication.translate("MainWindow", u"Appointments ", None))
        self.label_15.setText(QCoreApplication.translate("MainWindow", u"Welcome you at Appointments Booking Page", None))
        self.add_appointment_btn.setText(QCoreApplication.translate("MainWindow", u"Add Appointment", None))
        self.view_appointments_btn.setText(QCoreApplication.translate("MainWindow", u"View Appointments", None))
        self.remove_appointment_btn.setText(QCoreApplication.translate("MainWindow", u"Remove Appointment", None))
        self.reports_table_search_2.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Search Appointments here using Appointment_ID", None))
        self.label_17.setText("")
        self.label_18.setText(QCoreApplication.translate("MainWindow", u"Reports", None))
        self.label_19.setText(QCoreApplication.translate("MainWindow", u"Welcome you at Reports  Page", None))
        self.add_reportt_btn.setText(QCoreApplication.translate("MainWindow", u"Add Report", None))
        self.view_reports_btn.setText(QCoreApplication.translate("MainWindow", u"View Reports", None))
        self.remove_report_btn.setText(QCoreApplication.translate("MainWindow", u"Remove Report", None))
        self.reports_table_search.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Search Reports here using Report_ID", None))
        self.label_20.setText("")
        self.label_21.setText(QCoreApplication.translate("MainWindow", u"Payments", None))
        self.label_22.setText(QCoreApplication.translate("MainWindow", u"Welcome you at Payments  Page", None))
        self.add_payment_btn.setText(QCoreApplication.translate("MainWindow", u"Add New Payment", None))
        self.view_payments_btn.setText(QCoreApplication.translate("MainWindow", u"View Payments", None))
        self.remove_payment_btn.setText(QCoreApplication.translate("MainWindow", u"Remove Payments", None))
        self.reports_table_search_3.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Search Payments here using Patient_ID", None))
    # retranslateUi

