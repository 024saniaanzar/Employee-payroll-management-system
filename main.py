import tkinter as tk
from tkinter import messagebox

# Core Logic Function
def calculate_payroll():
    try:
        # Fetching Data from Input Fields
        emp_name = entry_name.get()
        emp_address = entry_address.get()
        emp_email= entry_email.get()
        basic_salary = float(entry_salary.get())
        grade = entry_grade.get().upper()

        if not emp_name or not emp_address:
            messagebox.showwarning("Warning", "Please fill in Name and Address")
            return

        # Business Logic: Allowance/Bonus based on Grade
        if grade == 'A':
            bonus = basic_salary * 0.25  # 25% Bonus
        elif grade == 'B':
            bonus = basic_salary * 0.15  # 15% Bonus
        else:
            bonus = basic_salary * 0.05  # 5% Bonus

        # Deductions
        tax = (basic_salary + bonus) * 0.10  # 10% Income Tax
        pf = basic_salary * 0.12            # 12% Provident Fund (PF)
        
        # Final Net Salary
        net_salary = (basic_salary + bonus) - (tax + pf)

        # Generating Output String
        payslip_data = (
            f"--- OFFICIAL PAY SLIP ---\n"
            f"Name: {emp_name}\n"
            f"Address: {emp_address}\n"
            f"Email: {emp_email}\n"
            f"Grade: {grade}\n"
            f"--------------------------\n"
            f"Gross Salary: ${basic_salary + bonus:,.2f}\n"
            f"Tax (10%):   -${tax:,.2f}\n"
            f"PF (12%):    -${pf:,.2f}\n"
            f"--------------------------\n"
            f"NET PAY:     ${net_salary:,.2f}"
        )
        
        # Displaying result in the label
        label_result.config(text=payslip_data, fg="#2c3e50")
        
    except ValueError:
        messagebox.showerror("Data Error", "Please enter a valid numeric value for Salary")

# --- GUI Initialization ---
root = tk.Tk()
root.title("Enterprise Payroll Solutions")
root.geometry("900x750")
root.config(bg="#a9c5cc")

# Header
tk.Label(root, text="Employee Payroll Management System", font=("Helvetica", 24, "bold"), bg="#a8c1c7").pack(pady=20)

# Input Helper Function
def add_field(label_text):
    tk.Label(root, text=label_text, bg="#ecf0f1", font=("Arial", 22)).pack()
    entry = tk.Entry(root, width=45, font=("Arial",14))
    entry.pack(pady=6)
    return entry

# Creating Fields
entry_name = add_field("Employee Full Name:")
entry_address = add_field("Residential Address:")
entry_email = add_field("Email Address:")
entry_salary = add_field("Monthly Basic Salary:")
entry_grade = add_field("Employee Grade (A, B, or C):")

# Action Button
tk.Button(root, text="GENERATE PAYSLIP", command=calculate_payroll, 
          bg="#2980b9", fg="white", font=("Arial", 13, "bold"), width=25, height=2).pack(pady=5)

# Result Box
label_result = tk.Label(root, text="", font=("Courier", 13), bg="white", 
                        relief="ridge", width=60, height=20, justify="left", padx=10)
label_result.pack(pady=5)

root.mainloop()