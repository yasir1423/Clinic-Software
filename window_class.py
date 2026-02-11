from PySide6.QtWidgets import *
from ui_window import Ui_MainWindow
from PySide6.QtGui import QStandardItemModel, QStandardItem
from add_patient_dialog import Ui_patient_dialog
from add_doctor_dialog import Ui_doctor_dialog
from add_appointmwnt_dialog import Ui_appointment_dialog
from add_report_dialog import Ui_report_dialog
from add_payment_dialog import Ui_payments_dialog
import os
import sqlite3
def get_db_path():
    db_path = os.path.join(
        os.getenv("LOCALAPPDATA"),
        "ClinicSoftware",
        "clinic.db"
    )
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    return db_path
class Window(QMainWindow,QDialog,Ui_MainWindow,Ui_patient_dialog,Ui_doctor_dialog,Ui_appointment_dialog,Ui_report_dialog,Ui_payments_dialog):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.setWindowTitle("Clinic Software")
        self.widget.setHidden(True)

        #switching to different pages
        self.dashboard_btn_1.clicked.connect(self.show_dashboard_page)
        self.dashboard_btn_2.clicked.connect(self.show_dashboard_page)
        self.patients_btn_1.clicked.connect(self.show_patients_page)
        self.patients_btn_2.clicked.connect(self.show_patients_page)
        self.doctors_btn_1.clicked.connect(self.show_doctors_page)
        self.doctors_btn_2.clicked.connect(self.show_doctors_page)
        self.appointments_btn_1.clicked.connect(self.show_appointments_page)
        self.appointments_btn_2.clicked.connect(self.show_appointments_page)
        self.reports_btn_1.clicked.connect(self.show_reports_page)
        self.reports_btn_2.clicked.connect(self.show_reports_page)
        self.payments_btn_1.clicked.connect(self.show_payments_page)
        self.payments_btn_2.clicked.connect(self.show_payments_page)

        #Patient Page
        self.add_new_patient_btn.clicked.connect(self.show_add_patient_dialog)
        self.pushButton.clicked.connect(self.view_patients)
        self.patients_search_line.textChanged.connect(self.search_patient_by_id)

        #Doctor Page
        self.add_doctor_btn.clicked.connect(self.show_add_doctor_dialog)
        self.view_doctors_btn.clicked.connect(self.view_doctors)
        self.remove_doctor_btn.clicked.connect(self.remove_doctor)

        #Appointment Page
        self.add_appointment_btn.clicked.connect(self.show_add_appointment_dialog)
        self.view_appointments_btn.clicked.connect(self.view_appointments)
        self.remove_appointment_btn.clicked.connect(self.remove_appointment)
        self.reports_table_search_2.textChanged.connect(self.search_appointment_by_id)

        #Report Page
        self.add_reportt_btn.clicked.connect(self.show_add_report_dialog)
        self.view_reports_btn.clicked.connect(self.view_reports)
        self.remove_report_btn.clicked.connect(self.remove_report)
        self.reports_table_search.textChanged.connect(self.search_report_by_id)

        #Payments page
        self.add_payment_btn.clicked.connect(self.show_add_payment_dialog)
        self.view_payments_btn.clicked.connect(self.view_payment)
        self.remove_payment_btn.clicked.connect(self.remove_payment)
        self.reports_table_search_3.textChanged.connect(self.search_payment_by_id)
        
        #Dashboard Page
        self.show_appoinyment_btn.clicked.connect(self.show_dashboard_appointments)
        
        

    def show_dashboard_page(self):
        self.stackedWidget.setCurrentIndex(0)
        self.update_total_doctors()
        self.update_total_patients()
        self.update_total_appointments()
    def show_patients_page(self):
        self.stackedWidget.setCurrentIndex(1)
        self.update_total_patients_1()
    def show_doctors_page(self):
        self.stackedWidget.setCurrentIndex(2)
    def show_appointments_page(self):
        self.stackedWidget.setCurrentIndex(3)
    def show_reports_page(self):
        self.stackedWidget.setCurrentIndex(4)
    def show_payments_page(self):
        self.stackedWidget.setCurrentIndex(5)

    def create_connection(self):
        self.connection=sqlite3.connect(get_db_path())
        return self.connection
    
    #Patient Dialog setup
    def show_add_patient_dialog(self):
        self.patient_dialog=QDialog()
        self.ui=Ui_patient_dialog()
        self.ui.setupUi(self.patient_dialog)
        self.ui.save_patients_btn.clicked.connect(self.save_patient)
        self.ui.cancel_patient_btn.clicked.connect(self.patient_dialog.close)
        self.patient_dialog.exec()
    
    #Doctor Dialog setup
    def show_add_doctor_dialog(self):
        self.doctor_dialog=QDialog()
        self.ui=Ui_doctor_dialog()
        self.ui.setupUi(self.doctor_dialog)
        self.ui.save_doctor_btn.clicked.connect(self.save_doctor)
        self.ui.cancel_doctor_btn.clicked.connect(self.doctor_dialog.close)
        self.doctor_dialog.exec()

    #Appointment Dialog setup
    def show_add_appointment_dialog(self):
        self.appointment_dialog=QDialog()
        self.ui=Ui_appointment_dialog()
        self.ui.setupUi(self.appointment_dialog)
        self.ui.save_appointment_btn.clicked.connect(self.save_appointment)
        self.ui.cancel_appointment_btn.clicked.connect(self.appointment_dialog.close)
        self.appointment_dialog.exec()

    #Report Dialog Setup
    def show_add_report_dialog(self):
        self.report_dialog=QDialog()
        self.ui=Ui_report_dialog()
        self.ui.setupUi(self.report_dialog)
        self.ui.save_report_btn.clicked.connect(self.save_report)
        self.ui.cancel_cancel_btn.clicked.connect(self.report_dialog.close)
        self.report_dialog.exec()
    
    #Payment Dialog Setup
    def show_add_payment_dialog(self):
        self.payment_dialog=QDialog()
        self.ui=Ui_payments_dialog()
        self.ui.setupUi(self.payment_dialog)
        self.ui.save_payment_btn.clicked.connect(self.save_payment)
        self.ui.cancel_payment_btn.clicked.connect(self.payment_dialog.close)
        self.payment_dialog.exec()
    


    def save_patient(self):
        self.crsr=self.create_connection().cursor()
        self.crsr.execute("""CREATE TABLE IF NOT EXISTS patients(
                          Name TEXT,
                          Patient_ID INTEGER PRIMARY KEY AUTOINCREMENT,
                          Gender TEXT,
                          Age INTEGER,
                          Doctor TEXT,
                          Admit_Date TEXT,
                          Phone INTEGER)""")
        self.new_patient=[self.ui.patient_line_1.text(),
                          self.ui.patient_line_2.text(),
                          self.ui.patient_line_3.currentText(),
                          self.ui.patient_line_4.text(),
                          self.ui.patient_line_5.text(),
                          self.ui.patient_line_6.text(),
                          self.ui.patient_line_7.text()]
        self.crsr.execute("INSERT INTO patients VALUES(?,?,?,?,?,?,?)",self.new_patient)
        self.ui.patient_line_1.clear()
        self.ui.patient_line_2.clear() 
        self.ui.patient_line_4.clear()
        self.ui.patient_line_5.clear()
        self.ui.patient_line_6.clear()
        self.ui.patient_line_7.clear()
        self.connection.commit()
        self.crsr.close()
    #function to view patients using QTableView
    def view_patients(self):
        self.crsr=self.create_connection().cursor()
        self.crsr.execute("SELECT * FROM patients")
        rows = self.crsr.fetchall()
        model = QStandardItemModel(len(rows), 7)
        model.setHorizontalHeaderLabels(
        ["Name", "Patient ID", "Gender", "Age", "Doctor", "Admit Date", "Phone"]
        )
        for row_idx, row in enumerate(rows):
            for col_idx, value in enumerate(row):
                model.setItem(row_idx, col_idx, QStandardItem(str(value)))
        self.patients_table.setModel(model)
        self.connection.commit()
        self.crsr.close()
    def search_patient_by_id(self):
        self.crsr = self.create_connection().cursor()
        patient_id = self.patients_search_line.text().strip()
        self.crsr.execute(
            "SELECT * FROM patients WHERE Patient_ID = ?",
            (patient_id,)
        )
        rows = self.crsr.fetchall()
        model = QStandardItemModel()
        model.setColumnCount(7)
        model.setHorizontalHeaderLabels(["Name", "Patient ID", "Gender", "Age", "Doctor", "Admit Date", "Phone"])
        for row_idx, row_data in enumerate(rows):
            for col_idx, value in enumerate(row_data):
                model.setItem(row_idx, col_idx, QStandardItem(str(value)))
        self.patients_table.setModel(model)
        self.connection.commit()
        self.crsr.close()
    def save_doctor(self):
        self.crsr=self.create_connection().cursor()
        self.crsr.execute("""CREATE TABLE IF NOT EXISTS doctors(
                          Name TEXT,
                          Education TEXT,
                          Specialization TEXT,
                          Schedule TEXT,
                          Clinic_Timing TEXT)""")
        self.new_doctor=[self.ui.doctor_line_1.text(),
                          self.ui.doctor_line_2.text(),
                          self.ui.doctor_line_3.text(),
                          self.ui.doctor_line_4.text(),
                          self.ui.doctor_line_5.text()]
        self.crsr.execute("INSERT INTO doctors VALUES(?,?,?,?,?)",self.new_doctor)
        self.ui.doctor_line_1.clear()
        self.ui.doctor_line_2.clear() 
        self.ui.doctor_line_3.clear()
        self.ui.doctor_line_4.clear()
        self.ui.doctor_line_5.clear()
        self.connection.commit()
        self.crsr.close()
    def view_doctors(self):
        self.crsr=self.create_connection().cursor()
        self.crsr.execute("SELECT * FROM doctors")
        rows = self.crsr.fetchall()
        model = QStandardItemModel(len(rows), 5)
        model.setHorizontalHeaderLabels(["Name", "Education", "Specialization", "Schedule", "Clinic Timing"])
        for row_idx, row in enumerate(rows):
            for col_idx, value in enumerate(row):
                model.setItem(row_idx, col_idx, QStandardItem(str(value)))
        self.doctor_table.setModel(model)
        self.connection.commit()
        self.crsr.close()
    def remove_doctor(self):
        self.crsr = self.create_connection().cursor()
        index = self.doctor_table.currentIndex()
        if not index.isValid():
            QMessageBox.warning(self, 'Warning', 'Please select a record to remove')
            return
        row = index.row()
        # assuming Doctor_ID is in column 1
        model = self.doctor_table.model()
        doctor_name = model.data(model.index(row, 0))
        question = QMessageBox.question(self,'Confirmation','Are you sure you want to delete this record?',QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if question == QMessageBox.StandardButton.Yes:
            sqlquery = "DELETE FROM doctors WHERE Name=?"
            self.crsr.execute(sqlquery, (doctor_name,))
            # remove row from view
            model.removeRow(row)
        self.connection.commit()
        self.connection.close()
    
    def save_appointment(self):
        self.crsr=self.create_connection().cursor()
        self.crsr.execute("""CREATE TABLE IF NOT EXISTS appointments(
                          Appointment_ID INTEGER PRIMARY KEY AUTOINCREMENT,
                          Patient TEXT,
                          Doctor TEXT,
                          Time TEXT,
                          Date TEXT,
                          Status TEXT,
                          Phone INTEGER)""")
        self.new_appointment=[self.ui.appointment_line_1.text(),
                          self.ui.appointment_line_2.text(),
                          self.ui.appointment_line_3.currentText(),
                          self.ui.appointment_line_4.text(),
                          self.ui.appointment_line_5.text(),
                          self.ui.appointment_line_6.currentText(),
                          self.ui.appointment_line_7.text()]
        self.crsr.execute("INSERT INTO appointments VALUES(?,?,?,?,?,?,?)",self.new_appointment)
        self.ui.appointment_line_1.clear()
        self.ui.appointment_line_2.clear() 
        self.ui.appointment_line_4.clear()
        self.ui.appointment_line_5.clear()
        self.ui.appointment_line_7.clear()
        self.connection.commit()
        self.crsr.close()
    def view_appointments(self):
        self.crsr=self.create_connection().cursor()
        self.crsr.execute("SELECT * FROM appointments")
        rows = self.crsr.fetchall()
        model = QStandardItemModel(len(rows), 7)
        model.setHorizontalHeaderLabels(["Appointment ID", "Patient", "Doctor", "Time", "Date", "Status", "Phone"])
        for row_idx, row in enumerate(rows):
            for col_idx, value in enumerate(row):
                model.setItem(row_idx, col_idx, QStandardItem(str(value)))
        self.appointments_table.setModel(model)
        self.connection.commit()
        self.crsr.close()

    def remove_appointment(self):
        self.crsr = self.create_connection().cursor()
        index = self.appointments_table.currentIndex()
        if not index.isValid():
            QMessageBox.warning(self, 'Warning', 'Please select a record to remove')
            return
        row = index.row()
        # assuming Appointment_ID is in column 0
        model = self.appointments_table.model()
        appointment_id = model.data(model.index(row, 0))
        question = QMessageBox.question(self,'Confirmation','Are you sure you want to delete this record?',QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if question == QMessageBox.StandardButton.Yes:
            sqlquery = "DELETE FROM appointments WHERE Appointment_ID=?"
            self.crsr.execute(sqlquery, (appointment_id,))
            # remove row from view
            model.removeRow(row)
        self.connection.commit()
        self.connection.close()
    def search_appointment_by_id(self):
        self.crsr = self.create_connection().cursor()
        appointment_id = self.reports_table_search_2.text().strip()
        self.crsr.execute(
            "SELECT * FROM appointments WHERE Appointment_ID = ?",
            (appointment_id,)
        )
        rows = self.crsr.fetchall()
        model = QStandardItemModel()
        model.setColumnCount(7)
        model.setHorizontalHeaderLabels(
            ["Appointment ID", "Patient", "Doctor", "Time", "Date", "Status", "Phone"]
        )
        for row_idx, row_data in enumerate(rows):
            for col_idx, value in enumerate(row_data):
                model.setItem(row_idx, col_idx, QStandardItem(str(value)))
        self.appointments_table.setModel(model)
        self.connection.commit()
        self.crsr.close()
    def save_report(self):
        self.crsr=self.create_connection().cursor()
        self.crsr.execute("""CREATE TABLE IF NOT EXISTS report(
                          Report_ID INTEGER PRIMARY KEY AUTOINCREMENT,
                          Patient TEXT,
                          Disease TEXT,
                          Admit_Date TEXT,
                          History TEXT,
                          Medicines TEXT,
                          Final_Result TEXT)""")
        self.new_report=[self.ui.report_line_1.text(),
                         self.ui.report_line_2.text(),
                         self.ui.report_line_3.text(),
                         self.ui.report_line_4.text(),
                         self.ui.report_line_5.text(),
                         self.ui.report_line_6.text(),
                         self.ui.report_line_7.currentText()]
        self.crsr.execute("INSERT INTO report VALUES(?,?,?,?,?,?,?)",self.new_report)
        self.ui.report_line_1.clear()
        self.ui.report_line_2.clear()
        self.ui.report_line_3.clear()
        self.ui.report_line_4.clear()
        self.ui.report_line_5.clear()
        self.ui.report_line_6.clear()
        self.connection.commit()
        self.crsr.close()
    def view_reports(self):
        self.crsr=self.create_connection().cursor()
        self.crsr.execute("SELECT * FROM report")
        rows = self.crsr.fetchall()
        model = QStandardItemModel(len(rows), 7)
        model.setHorizontalHeaderLabels(["Report_ID", "Patient", "Disease", "Admit_Date", "History", "Medicines", "Final_Result"])
        for row_idx, row in enumerate(rows):
            for col_idx, value in enumerate(row):
                model.setItem(row_idx, col_idx, QStandardItem(str(value)))
        self.reports_table.setModel(model)
        self.connection.commit()
        self.crsr.close()
    def remove_report(self):
        self.crsr = self.create_connection().cursor()
        index = self.reports_table.currentIndex()
        if not index.isValid():
            QMessageBox.warning(self, 'Warning', 'Please select a record to remove')
            return
        row = index.row()
        model = self.reports_table.model()
        report_id = model.data(model.index(row, 0))
        question = QMessageBox.question(self,'Confirmation','Are you sure you want to delete this record?',QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if question == QMessageBox.StandardButton.Yes:
            sqlquery = "DELETE FROM report WHERE Report_ID=?"
            self.crsr.execute(sqlquery, (report_id,))
            # remove row from view
            model.removeRow(row)
        self.connection.commit()
        self.connection.close()
    def search_report_by_id(self):
        self.crsr = self.create_connection().cursor()
        report_id = self.reports_table_search.text().strip()
        self.crsr.execute("SELECT * FROM report WHERE Report_ID=?",(report_id,))
        rows = self.crsr.fetchall()
        model = QStandardItemModel()
        model.setColumnCount(7)
        model.setHorizontalHeaderLabels(["Report_ID", "Patient", "Disease", "Admit_Date", "History", "Medicines", "Final_Result"])
        for row_idx, row_data in enumerate(rows):
            for col_idx, value in enumerate(row_data):
                model.setItem(row_idx, col_idx, QStandardItem(str(value)))
        self.reports_table.setModel(model)
        self.connection.commit()
        self.crsr.close()
    def save_payment(self):
        self.crsr=self.create_connection().cursor()
        self.crsr.execute("""CREATE TABLE IF NOT EXISTS payment(
                          Payment_ID INTEGER PRIMARY KEY AUTOINCREMENT,
                          Patient TEXT,
                          Patient_ID INTEGER,
                          Amount INTEGER,
                          Doctor TEXT,
                          Status TEXT)""")
        self.new_payment=[self.ui.payment_line_1.text(),
                          self.ui.payment_line_2.text(),
                          self.ui.payment_line_3.text(),
                          self.ui.payment_line_4.text(),
                          self.ui.payment_line_5.currentText(),
                          self.ui.payment_line_6.currentText()]
        self.crsr.execute("INSERT INTO payment VALUES(?,?,?,?,?,?)",self.new_payment)
        self.ui.payment_line_1.clear()
        self.ui.payment_line_2.clear()
        self.ui.payment_line_3.clear() 
        self.ui.payment_line_4.clear()
        self.connection.commit()
        self.crsr.close()
    def view_payment(self):
        self.crsr=self.create_connection().cursor()
        self.crsr.execute("SELECT * FROM payment")
        rows = self.crsr.fetchall()
        model = QStandardItemModel(len(rows), 6)
        model.setHorizontalHeaderLabels(["Payment_ID", "Patient", "Patient_ID", "Amount", "Doctor","Status"])
        for row_idx, row in enumerate(rows):
            for col_idx, value in enumerate(row):
                model.setItem(row_idx, col_idx, QStandardItem(str(value)))
        self.reports_table_2.setModel(model)
        self.connection.commit()
        self.crsr.close()
    def remove_payment(self):
        self.crsr = self.create_connection().cursor()
        index = self.reports_table_2.currentIndex()
        if not index.isValid():
            QMessageBox.warning(self, 'Warning', 'Please select a record to remove')
            return
        row = index.row()
        model = self.reports_table_2.model()
        payment_id = model.data(model.index(row, 0))
        question = QMessageBox.question(self,'Confirmation','Are you sure you want to delete this record?',QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if question == QMessageBox.StandardButton.Yes:
            sqlquery = "DELETE FROM payment WHERE Payment_ID=?"
            self.crsr.execute(sqlquery, (payment_id,))
            # remove row from view
            model.removeRow(row)
        self.connection.commit()
        self.connection.close()
    def search_payment_by_id(self):
        self.crsr = self.create_connection().cursor()
        payment_id = self.reports_table_search_3.text().strip()
        self.crsr.execute("SELECT * FROM payment WHERE Payment_ID=?",(payment_id,))
        rows = self.crsr.fetchall()
        model = QStandardItemModel()
        model.setColumnCount(6)
        model.setHorizontalHeaderLabels(["Payment_ID", "Patient", "Patient_ID", "Amount", "Doctor","Status"])
        for row_idx, row_data in enumerate(rows):
            for col_idx, value in enumerate(row_data):
                model.setItem(row_idx, col_idx, QStandardItem(str(value)))
        self.reports_table_2.setModel(model)
        self.connection.commit()
        self.crsr.close()
    def show_dashboard_appointments(self):
        self.crsr=self.create_connection().cursor()
        self.crsr.execute("SELECT * FROM appointments")
        rows = self.crsr.fetchall()
        model = QStandardItemModel(len(rows), 7)
        model.setHorizontalHeaderLabels(["Appointment ID", "Patient", "Doctor", "Time", "Date", "Status", "Phone"])
        for row_idx, row in enumerate(rows):
            for col_idx, value in enumerate(row):
                model.setItem(row_idx, col_idx, QStandardItem(str(value)))
        self.dashboard_table.setModel(model)
        self.connection.commit()
        self.crsr.close()

    #Functions to update counting labels on dashboard like patients:9 etc
    def update_total_patients(self):
        self.crsr=self.create_connection().cursor()
        self.crsr.execute("SELECT COUNT(*) FROM patients")
        count = self.crsr.fetchone()[0]
        self.crsr.close()
        self.patients_label.setText(str(count))
    def update_total_doctors(self):
        self.crsr=self.create_connection().cursor()
        self.crsr.execute("SELECT COUNT(*) FROM doctors")
        count = self.crsr.fetchone()[0]
        self.crsr.close()
        self.doctors_label.setText(str(count))
    def update_total_appointments(self):
        self.crsr=self.create_connection().cursor()
        self.crsr.execute("SELECT COUNT(*) FROM appointments")
        count = self.crsr.fetchone()[0]
        self.crsr.close()
        self.appointments_label.setText(str(count))
    #function to update total patient label on patient page
    def update_total_patients_1(self):
        self.crsr=self.create_connection().cursor()
        self.crsr.execute("SELECT COUNT(*) FROM patients")
        count = self.crsr.fetchone()[0]
        self.crsr.close()
        self.patients_label_2.setText(str(count))

    




