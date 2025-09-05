import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QTabWidget, QLabel, QLineEdit, QTextEdit,
    QPushButton, QVBoxLayout, QHBoxLayout, QMessageBox
)

class PayrollSystem(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Payroll System Prototype")
        self.resize(600, 400)

        self.tabs = QTabWidget()
        
        # Initialize data storage dictionary
        self.employee_data = {}
        self.attendance_data = {}
        self.gross_salary = 0
        self.tax_deductions = 0
        self.loan_deductions = 0
        self.net_salary = 0

        # Setup tabs
        self.tabs.addTab(self.employee_records_tab(), "Employee Records")
        self.tabs.addTab(self.attendance_tab(), "Attendance Data")
        self.tabs.addTab(self.compute_gross_tab(), "Compute Gross Salary")
        self.tabs.addTab(self.deduct_taxes_tab(), "Deduct Taxes & Contributions")
        self.tabs.addTab(self.deduct_loans_tab(), "Deduct Loans/Others")
        self.tabs.addTab(self.compute_net_tab(), "Compute Net Salary & Payslip")
        self.tabs.addTab(self.send_bank_tab(), "Send to Bank")
        self.tabs.addTab(self.confirm_deposit_tab(), "Confirm Deposit")

        layout = QVBoxLayout()
        layout.addWidget(self.tabs)
        self.setLayout(layout)

        # Apply maroon color theme stylesheet
        self.apply_maroon_theme()

    def apply_maroon_theme(self):
        maroon_stylesheet = """
            QWidget {
                background-color: #5D100A; /* Softer, muted maroon */
                color: #E6D8D8; /* Warm off-white text */
                font-family: Arial, sans-serif;
                font-size: 16px;
            }
            QTabWidget::pane {
                border: 1px solid #4A1F1F;
                background: #4A1F1F;
            }
            QTabBar::tab {
                background: #5C2A2A;
                color: #E6D8D8;
                padding: 8px;
                border: 1px solid #4A1F1F;
                border-bottom-color: #5C2A2A;
                min-width: 100px;
                border-top-left-radius: 6px;
                border-top-right-radius: 6px;
            }
            QTabBar::tab:selected, QTabBar::tab:hover {
                background: #7B3B3B; /* Slightly lighter muted maroon */
                color: #F5E9E9;
                border-color: #7B3B3B;
                border-bottom-color: #7B3B3B;
            }
            QPushButton {
                background-color: #7B3B3B;
                color: #F5E9E9;
                border: 1px solid #4A1F1F;
                padding: 6px;
                border-radius: 6px;
            }
            QPushButton:hover {
                background-color: #8C4B4B;
            }
            QLineEdit, QTextEdit {
                background-color: #6A3A3A;
                color: #E6D8D8;
                border: 7px solid #4A1F1F;
                border-radius: 10px;
                padding: 8px;
                selection-background-color: #B07B7B;
                selection-color: #3B1F1F;
            }
            QLabel {
                font-weight: bold;
            }
            QMessageBox {
                background-color: #5C2A2A;
                color: #E6D8D8;
            }
        """
        self.setStyleSheet(maroon_stylesheet)

    # Tab 1: Enter Employee Records
    def employee_records_tab(self):
        tab = QWidget()
        layout = QVBoxLayout()

        self.rate_input = QLineEdit()
        self.position_input = QLineEdit()
        self.benefits_input = QLineEdit()

        layout.addWidget(QLabel("Enter Rate:"))
        layout.addWidget(self.rate_input)
        layout.addWidget(QLabel("Enter Position:"))
        layout.addWidget(self.position_input)
        layout.addWidget(QLabel("Enter Benefits Details:"))
        layout.addWidget(self.benefits_input)

        save_btn = QPushButton("Save Employee Records")
        save_btn.clicked.connect(self.save_employee_records)
        layout.addWidget(save_btn)

        tab.setLayout(layout)
        return tab

    def save_employee_records(self):
        rate_text = self.rate_input.text().strip()
        position_text = self.position_input.text().strip()
        benefits_text = self.benefits_input.text().strip()
        if not rate_text or not position_text or not benefits_text:
            QMessageBox.warning(self, "Missing Input", "Please fill in all fields before saving.")
            return
        try:
            rate = float(rate_text)
        except ValueError:
            QMessageBox.warning(self, "Invalid Input", "Rate must be a number.")
            return
        self.employee_data['rate'] = rate
        self.employee_data['position'] = position_text
        self.employee_data['benefits'] = benefits_text
        QMessageBox.information(self, "Saved", "Employee Records saved.")
        print(f"Employee Data: {self.employee_data}")

    # Tab 2: Input Attendance Data
    def attendance_tab(self):
        tab = QWidget()
        layout = QVBoxLayout()

        self.days_worked_input = QLineEdit()
        self.overtime_input = QLineEdit()
        self.leaves_input = QLineEdit()

        layout.addWidget(QLabel("Days Worked:"))
        layout.addWidget(self.days_worked_input)
        layout.addWidget(QLabel("Overtime Hours:"))
        layout.addWidget(self.overtime_input)
        layout.addWidget(QLabel("Leaves Taken:"))
        layout.addWidget(self.leaves_input)

        save_btn = QPushButton("Save Attendance Data")
        save_btn.clicked.connect(self.save_attendance_data)
        layout.addWidget(save_btn)

        tab.setLayout(layout)
        return tab

    def save_attendance_data(self):
        self.attendance_data['days_worked'] = float(self.days_worked_input.text() or 0)
        self.attendance_data['overtime'] = float(self.overtime_input.text() or 0)
        self.attendance_data['leaves'] = float(self.leaves_input.text() or 0)
        QMessageBox.information(self, "Saved", "Attendance Data saved.")
        print(f"Attendance Data: {self.attendance_data}")

    # Tab 3: Compute Gross Salary
    def compute_gross_tab(self):
        tab = QWidget()
        layout = QVBoxLayout()

        self.gross_salary_label = QLabel("Gross Salary: 0.00")
        compute_btn = QPushButton("Compute Gross Salary")
        compute_btn.clicked.connect(self.compute_gross_salary)

        layout.addWidget(self.gross_salary_label)
        layout.addWidget(compute_btn)

        tab.setLayout(layout)
        return tab

    def compute_gross_salary(self):
        # Dummy computation: (rate * days_worked) + (overtime * rate * 1.5)
        rate = self.employee_data.get('rate', 0)
        days = self.attendance_data.get('days_worked', 0)
        overtime = self.attendance_data.get('overtime', 0)

        self.gross_salary = (rate * days) + (overtime * rate * 1.5)

        self.gross_salary_label.setText(f"Gross Salary: {self.gross_salary:.2f}")
        QMessageBox.information(self, "Computed", "Gross Salary computed.")
        print(f"Gross Salary: {self.gross_salary}")

    # Tab 4: Deduct Taxes & Contributions
    def deduct_taxes_tab(self):
        tab = QWidget()
        layout = QVBoxLayout()

        self.sss_input = QLineEdit("500")  # Dummy default
        self.philhealth_input = QLineEdit("200")
        self.pagibig_input = QLineEdit("100")

        layout.addWidget(QLabel("SSS Deduction:"))
        layout.addWidget(self.sss_input)
        layout.addWidget(QLabel("PhilHealth Deduction:"))
        layout.addWidget(self.philhealth_input)
        layout.addWidget(QLabel("Pag-IBIG Deduction:"))
        layout.addWidget(self.pagibig_input)

        deduct_btn = QPushButton("Deduct Taxes/Contributions")
        deduct_btn.clicked.connect(self.deduct_taxes_contributions)

        layout.addWidget(deduct_btn)
        tab.setLayout(layout)
        return tab

    def deduct_taxes_contributions(self):
        sss = float(self.sss_input.text() or 0)
        philhealth = float(self.philhealth_input.text() or 0)
        pagibig = float(self.pagibig_input.text() or 0)

        self.tax_deductions = sss + philhealth + pagibig
        QMessageBox.information(self, "Deducted", "Taxes and contributions deducted.")
        print(f"Taxes & Contributions Deducted: {self.tax_deductions}")

    # Tab 5: Deduct Loans / Other Deductions
    def deduct_loans_tab(self):
        tab = QWidget()
        layout = QVBoxLayout()

        self.loans_input = QLineEdit("0")

        layout.addWidget(QLabel("Loans / Other Deductions:"))
        layout.addWidget(self.loans_input)

        deduct_btn = QPushButton("Deduct Loans/Others")
        deduct_btn.clicked.connect(self.deduct_loans_other)

        layout.addWidget(deduct_btn)
        tab.setLayout(layout)
        return tab

    def deduct_loans_other(self):
        self.loan_deductions = float(self.loans_input.text() or 0)
        QMessageBox.information(self, "Deducted", "Loans and other deductions applied.")
        print(f"Loans/Other Deductions Deducted: {self.loan_deductions}")

    # Tab 6: Compute Net Salary & Generate Payslip
    def compute_net_tab(self):
        tab = QWidget()
        layout = QVBoxLayout()

        self.net_salary_label = QLabel("Net Salary: 0.00")
        self.payslip = QTextEdit()
        self.payslip.setReadOnly(True)

        compute_btn = QPushButton("Compute Net Salary & Generate Payslip")
        compute_btn.clicked.connect(self.compute_net_salary_and_generate_payslip)

        layout.addWidget(self.net_salary_label)
        layout.addWidget(compute_btn)
        layout.addWidget(QLabel("Payslip:"))
        layout.addWidget(self.payslip)

        tab.setLayout(layout)
        return tab

    def compute_net_salary_and_generate_payslip(self):
        self.net_salary = self.gross_salary - self.tax_deductions - self.loan_deductions
        self.net_salary_label.setText(f"Net Salary: {self.net_salary:.2f}")

        payslip_text = f"""
        Payslip
        -------------
        Position: {self.employee_data.get('position', '-')}\n
        Rate: {self.employee_data.get('rate', 0)}\n
        Benefits: {self.employee_data.get('benefits', '-')}\n
        Days Worked: {self.attendance_data.get('days_worked', 0)}\n
        Overtime: {self.attendance_data.get('overtime', 0)}\n
        Gross Salary: {self.gross_salary:.2f}\n
        Tax Deductions: {self.tax_deductions:.2f}\n
        Loan Deductions: {self.loan_deductions:.2f}\n
        ----------------------\n
        Net Salary: {self.net_salary:.2f}
        """

        self.payslip.setPlainText(payslip_text)
        QMessageBox.information(self, "Generated", "Net Salary computed and payslip generated.")
        print("Payslip generated.")

    # Tab 7: Send Salary Details to Bank
    def send_bank_tab(self):
        tab = QWidget()
        layout = QVBoxLayout()

        self.bank_status_label = QLabel("Bank Transfer Status: Not sent")
        send_btn = QPushButton("Send Salary Details to Bank")
        send_btn.clicked.connect(self.send_salary_to_bank)

        layout.addWidget(self.bank_status_label)
        layout.addWidget(send_btn)

        tab.setLayout(layout)
        return tab

    def send_salary_to_bank(self):
        # Dummy function to simulate sending
        if self.net_salary <= 0:
            QMessageBox.warning(self, "Error", "Compute net salary first.")
            return
        self.bank_status_label.setText("Bank Transfer Status: Sent to Bank")
        QMessageBox.information(self, "Sent", "Salary details sent to bank.")
        print("Salary details sent to bank.")

    # Tab 8: Confirm Salary Deposited
    def confirm_deposit_tab(self):
        tab = QWidget()
        layout = QVBoxLayout()

        self.deposit_status_label = QLabel("Salary Deposited: No")
        confirm_btn = QPushButton("Confirm Salary Deposited")
        confirm_btn.clicked.connect(self.confirm_salary_deposit)

        layout.addWidget(self.deposit_status_label)
        layout.addWidget(confirm_btn)

        tab.setLayout(layout)
        return tab

    def confirm_salary_deposit(self):
        # Dummy confirmation
        self.deposit_status_label.setText("Salary Deposited: Yes")
        QMessageBox.information(self, "Confirmed", "Salary deposit confirmed.")
        print("Salary deposited to employee account.")

def main():
    app = QApplication(sys.argv)
    window = PayrollSystem()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()