import mysql.connector
from datetime import datetime
import tkinter as tk
from tkinter import messagebox, simpledialog


conn = mysql.connector.connect(
    host="localhost",
    user="127project",
    password="127",
    database="membership_system"
)
cursor = conn.cursor()



def UI():
    root = tk.Tk()
    root.title("Membership Management System")
    root.geometry("750x600")
    root.configure(bg="#FAFCFF") 

    frame = tk.Frame(root, bg="#FAFCFF")
    frame.pack(pady=30)

    
    buttonbackground = "#117A65" 
    buttonfont = "black"
    buttonclickedactive = "#148F77"
    labelfont = "gray"

    
    titleLabel = tk.Label(root, text="Welcome to Membership Management System",  bg="#FAFCFF", fg="black", font=('Arial', 18))
    titleLabel.pack(pady=10)

    
    def Window(title, text):
        win = tk.Toplevel(root)
        win.title(title)
        win.geometry("650x450")
        win.configure(bg="#34495E")

        text_widget = tk.Text(win, wrap=tk.WORD, bg="#1C2833", fg="white", relief=tk.FLAT)
        text_widget.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)
        text_widget.insert(tk.END, text)
        text_widget.config(state=tk.DISABLED)

        btn_close = tk.Button(win, text="Close", command=win.destroy,
                               bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive)
        btn_close.pack(pady=10, ipadx=10, ipady=5)

    
    def ViewAllMembers():
        cursor.execute("SELECT * FROM MEMBER")
        rows = cursor.fetchall()
        if not rows:
            messagebox.showinfo("Members", "No members found.")
            return
        display = ""
        header = f"{'Student Number'} | {'Username'} \t\t| {'Name'} \t\t| {'Course'} \t| {'Sex'}\n"
        display += header
        display += "-" * len(header) + "\n"

        for r in rows:
            full_name = f"{r[3]} {r[4] or ''} {r[5]}"
            display += f"{r[0]} | {r[1]} \t\t| {full_name} \t\t| {r[6]} \t| {r[7]}\n"

        Window("All Members", display)

    
    def ViewAllOrg():
        cursor.execute("SELECT * FROM ORGANIZATION")
        rows = cursor.fetchall()
        if not rows:
            messagebox.showinfo("Organizations", "No organizations found.")
            return
        display = ""

        # Define header with proper spacing
        header = f"{'Org ID'} | {'Username'} \t\t| {'Name'}\n"
        display += header
        display += "-" * (len(header) - 1) + "\n"

        for r in rows:
            
            display += f"{str(r[0])} | {str(r[1])} \t\t| {str(r[3])}\n"

        Window("All Organizations", display)

    
    def ViewAllFee():
        cursor.execute("SELECT * FROM FEE")
        rows = cursor.fetchall()
        if not rows:
            messagebox.showinfo("Fees", "No fees found.")
            return
        display = ""
        

        header = f"{'Fee ID'} | {'Description'} \t\t\t| {'Amount'} | {'Date Paid'} | {'Deadline'} | {'Student Number'} | {'Organization ID'}\n"
        display += header
        display += "-" * (len(header) - 1) + "\n"

        for r in rows:
            display += f"{str(r[0])} | {str(r[1])} \t\t\t| {str(r[2])} | {str(r[3])} | {str(r[4])} | {str(r[5])} | {str(r[6])}\n"

        Window("All Fees", display)

    
    def ViewAllServes():
        cursor.execute("SELECT * FROM SERVES")
        rows = cursor.fetchall()
        if not rows:
            messagebox.showinfo("Membership Records", "No membership records found.")
            return
        
        display = ""

        header = f"{'Student Number'} | {'Organization ID'} \t\t\t| {'Role'} | {'Committee'} | {'Status'} | {'Academic Year'} | {'Semester'}\n"
        display += header
        display += "-" * (len(header) - 1) + "\n"

        for r in rows:
            display += f"{str(r[0])} | {str(r[1])} \t\t\t| {str(r[2])} | {str(r[3])} | {str(r[4])} | {str(r[5])} | {str(r[6])}\n"

        Window("All Membership Records", display)

    def AddMember():
        while True:
            student_num = simpledialog.askstring("Input", "Student Number:", parent=root)
            if student_num is None:
                # Cancel clicked, go back to homepage by returning early
                return
            if student_num != "":
                break
            messagebox.showwarning("Input needed", "Please enter the Student Number to proceed.")

        while True:
            username = simpledialog.askstring("Input", "Username:", parent=root)
            if username is None:
                return
            if username != "":
                break
            messagebox.showwarning("Input needed", "Please enter the Username to proceed.")

        while True:
            password = simpledialog.askstring("Input", "Password:", show="*", parent=root)
            if password is None:
                return
            if password != "":
                break
            messagebox.showwarning("Input needed", "Please enter the Password to proceed.")

        while True:
            fname = simpledialog.askstring("Input", "First Name:", parent=root)
            if fname is None:
                return
            if fname != "":
                break
            messagebox.showwarning("Input needed", "Please enter the First Name to proceed.")

        mname = simpledialog.askstring("Input", "Middle Name (optional):", parent=root)
        if mname is None:
            # If you want to treat cancel here as going back to homepage
            return

        while True:
            lname = simpledialog.askstring("Input", "Last Name:", parent=root)
            if lname is None:
                return
            if lname != "":
                break
            messagebox.showwarning("Input needed", "Please enter the Last Name to proceed.")

        while True:
            course = simpledialog.askstring("Input", "Course:", parent=root)
            if course is None:
                return
            if course != "":
                break
            messagebox.showwarning("Input needed", "Please enter the Course to proceed.")

        while True:
            sex = simpledialog.askstring("Input", "Sex (M/F):", parent=root)
            if sex is None:
                return
            if sex != "":
                sex = sex.upper()
                if sex == "M" or sex == "F":
                    break
            messagebox.showwarning("Input needed", "Please enter M or F for sex.")

        try:
            sql = """INSERT INTO MEMBER 
                    (student_num, member_username, member_password, fname, mname, lname, course, sex) 
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"""
            cursor.execute(sql, (student_num, username, password, fname, mname, lname, course, sex))
            conn.commit()
            messagebox.showinfo("Success", "Member added successfully!")
        except mysql.connector.Error as e:
            messagebox.showerror("Error", "Failed to add member: " + str(e))
            conn.rollback()



    
    def UpdateMember():
        while True:
            student_num = simpledialog.askstring("Input", "Student Number of member to update:", parent=root)
            
            if student_num == None or student_num == "":
                return
            
            
            cursor.execute("SELECT * FROM MEMBER WHERE student_num = %s", (student_num,))
            member = cursor.fetchone()
            if member != None:
                break
            else:
                messagebox.showinfo("Info", "Student Number not found.")

        
        username = simpledialog.askstring("Input", "New Username (current: {}):".format(member[1]), parent=root)
        if username == None:
            return

        password = simpledialog.askstring("Input", "New Password (leave blank to keep current):", show="*", parent=root)
        if password == None:
            return

        fname = simpledialog.askstring("Input", "New First Name (current: {}):".format(member[3]), parent=root)
        if fname == None:
            return

        mname = simpledialog.askstring("Input", "New Middle Name (current: {}):".format(member[4] if member[4] != None else ""), parent=root)
        if mname == None:
            return

        lname = simpledialog.askstring("Input", "New Last Name (current: {}):".format(member[5]), parent=root)
        if lname == None:
            return

        course = simpledialog.askstring("Input", "New Course (current: {}):".format(member[6]), parent=root)
        if course == None:
            return

        sex = simpledialog.askstring("Input", "New Sex (M/F) (current: {}):".format(member[7]), parent=root)
        if sex == None:
            return

        
        if sex != "":
            sex_upper = sex.upper()
            if sex_upper != "M" and sex_upper != "F":
                messagebox.showerror("Error", "Invalid sex input.")
                return
        else:
            sex_upper = member[7]

        
        if username == "":
            username_val = member[1]
        else:
            username_val = username

        if password == "":
            password_val = member[2]
        else:
            password_val = password

        if fname == "":
            fname_val = member[3]
        else:
            fname_val = fname

        if mname == "":
            mname_val = member[4]
        else:
            mname_val = mname

        if lname == "":
            lname_val = member[5]
        else:
            lname_val = lname

        if course == "":
            course_val = member[6]
        else:
            course_val = course

        sex_val = sex_upper

        try:
            sql = """
            UPDATE MEMBER SET member_username=%s, member_password=%s, fname=%s, mname=%s, lname=%s, course=%s, sex=%s
            WHERE student_num=%s
            """
            cursor.execute(sql, (username_val, password_val, fname_val, mname_val, lname_val, course_val, sex_val, student_num))
            conn.commit()
            messagebox.showinfo("Success", "Member updated successfully!")
        except mysql.connector.Error as e:
            messagebox.showerror("Error", "Failed to update member: {}".format(e))
            conn.rollback()


    def DeleteMember():
        while True:
            student_num = simpledialog.askstring("Input", "Student Number of member to delete:", parent=root)
            
            if student_num == None or student_num == "":
                return

            
            cursor.execute("SELECT * FROM MEMBER WHERE student_num = %s", (student_num,))
            member = cursor.fetchone()
            if member != None:
                break  
            else:
                messagebox.showinfo("Info", "Member not found.")

        confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete member {student_num}?")
        if confirm == False:
            return

        try:
            cursor.execute("DELETE FROM MEMBER WHERE student_num = %s", (student_num,))
            conn.commit()
            if cursor.rowcount > 0:
                messagebox.showinfo("Success", "Member deleted successfully!")
            else:
                messagebox.showinfo("Info", "No member found with that Student Number.")
        except mysql.connector.Error as e:
            messagebox.showerror("Error", "Failed to delete member: {}".format(e))
            conn.rollback()


    def AddOrg():
        while True:
            org_id = simpledialog.askstring("Input", "Organization ID:", parent=root)
            if org_id is None:
                return
            if org_id != "":
                break
            messagebox.showwarning("Input needed", "Please enter the Organization ID to proceed.")

        while True:
            username = simpledialog.askstring("Input", "Organization Username:", parent=root)
            if username is None:
                return
            if username != "":
                break
            messagebox.showwarning("Input needed", "Please enter the Organization Username to proceed.")

        while True:
            password = simpledialog.askstring("Input", "Password:", show="*", parent=root)
            if password is None:
                return
            if password != "":
                break
            messagebox.showwarning("Input needed", "Please enter the Password to proceed.")

        while True:
            org_name = simpledialog.askstring("Input", "Organization Name:", parent=root)
            if org_name is None:
                return
            if org_name != "":
                break
            messagebox.showwarning("Input needed", "Please enter the Organization Name to proceed.")

        try:
            sql = """INSERT INTO ORGANIZATION (org_id, org_username, org_password, org_name)
                    VALUES (%s, %s, %s, %s)"""
            cursor.execute(sql, (org_id, username, password, org_name))
            conn.commit()
            messagebox.showinfo("Success", "Organization added successfully!")
        except mysql.connector.Error as e:
            messagebox.showerror("Error", f"Failed to add organization: {e}")
            conn.rollback()


    def DeleteOrg():
        while True:
            org_id = simpledialog.askstring("Input", "Organization ID to delete:", parent=root)
            if org_id is None:
                return
            if org_id != "":
                break
            messagebox.showwarning("Input needed", "Please enter the Organization ID to proceed.")

        confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete organization {org_id}?")
        if not confirm:
            return

        try:
            cursor.execute("DELETE FROM ORGANIZATION WHERE org_id = %s", (org_id,))
            conn.commit()
            if cursor.rowcount > 0:
                messagebox.showinfo("Success", "Organization deleted successfully!")
            else:
                messagebox.showinfo("Info", "No organization found with that ID.")
        except mysql.connector.Error as e:
            messagebox.showerror("Error", f"Failed to delete organization: {e}")
            conn.rollback()

    
    def ValidateDate(date_text):
        try:
            datetime.strptime(date_text, "%Y-%m-%d")
            return True
        except ValueError:
            return False

    def AddFee():
        while True:
            fee_id = simpledialog.askstring("Input", "Fee ID:", parent=root)
            if fee_id is None:
                return
            if fee_id != "":
                break
            messagebox.showwarning("Input needed", "Please enter the Fee ID to proceed.")

        while True:
            fee_description = simpledialog.askstring("Input", "Fee Description:", parent=root)
            if fee_description is None:
                return
            if fee_description != "":
                break
            messagebox.showwarning("Input needed", "Please enter the Fee Description to proceed.")

        while True:
            fee_amount = simpledialog.askstring("Input", "Fee Amount (numeric):", parent=root)
            if fee_amount is None:
                return
            if fee_amount.isdigit():
                break
            messagebox.showerror("Error", "Invalid fee amount. Please enter a numeric value.")

        while True:
            date_paid = simpledialog.askstring("Input", "Date Paid (YYYY-MM-DD):", parent=root)
            if date_paid is None:
                return
            if ValidateDate(date_paid):
                break
            messagebox.showerror("Error", "Invalid date format for Date Paid. Please enter YYYY-MM-DD.")

        while True:
            deadline = simpledialog.askstring("Input", "Deadline (YYYY-MM-DD):", parent=root)
            if deadline is None:
                return
            if ValidateDate(deadline):
                break
            messagebox.showerror("Error", "Invalid date format for Deadline. Please enter YYYY-MM-DD.")

        while True:
            student_num = simpledialog.askstring("Input", "Student Number:", parent=root)
            if student_num is None:
                return
            if student_num != "":
                break
            messagebox.showwarning("Input needed", "Please enter the Student Number to proceed.")

        while True:
            org_id = simpledialog.askstring("Input", "Organization ID:", parent=root)
            if org_id is None:
                return
            if org_id != "":
                break
            messagebox.showwarning("Input needed", "Please enter the Organization ID to proceed.")

        try:
            sql = """INSERT INTO FEE (fee_id, fee_description, fee_amount, date_paid, deadline, student_num, org_id)
                    VALUES (%s, %s, %s, %s, %s, %s, %s)"""
            cursor.execute(sql, (fee_id, fee_description, fee_amount, date_paid, deadline, student_num, org_id))
            conn.commit()
            messagebox.showinfo("Success", "Fee added successfully!")
        except mysql.connector.Error as e:
            messagebox.showerror("Error", f"Failed to add fee: {e}")
            conn.rollback()

    def DeleteFee():
        while True:
            fee_id = simpledialog.askstring("Input", "Fee ID to delete:", parent=root)
            if fee_id is None:
                return
            if fee_id != "":
                break
            messagebox.showwarning("Input needed", "Please enter the Fee ID to proceed.")

        confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete fee {fee_id}?")
        if not confirm:
            return

        try:
            cursor.execute("DELETE FROM FEE WHERE fee_id = %s", (fee_id,))
            conn.commit()
            if cursor.rowcount > 0:
                messagebox.showinfo("Success", "Fee deleted successfully!")
            else:
                messagebox.showinfo("Info", "No fee found with that ID.")
        except mysql.connector.Error as e:
            messagebox.showerror("Error", f"Failed to delete fee: {e}")
            conn.rollback()


    def AddMembership():
        while True:
            student_num = simpledialog.askstring("Input", "Student Number:", parent=root)
            if student_num is None:
                return
            if student_num != "":
                break
            messagebox.showwarning("Input needed", "Please enter the Student Number to proceed.")

        while True:
            org_id = simpledialog.askstring("Input", "Organization ID:", parent=root)
            if org_id is None:
                return
            if org_id != "":
                break
            messagebox.showwarning("Input needed", "Please enter the Organization ID to proceed.")

        while True:
            role = simpledialog.askstring("Input", "Role:", parent=root)
            if role is None:
                return
            if role != "":
                break
            messagebox.showwarning("Input needed", "Please enter the Role to proceed.")

        while True:
            committee = simpledialog.askstring("Input", "Committee:", parent=root)
            if committee is None:
                return
            if committee != "":
                break
            messagebox.showwarning("Input needed", "Please enter the Committee to proceed.")

        while True:
            status = simpledialog.askstring("Input", "Status:", parent=root)
            if status is None:
                return
            if status != "":
                break
            messagebox.showwarning("Input needed", "Please enter the Status to proceed.")

        while True:
            academic_year = simpledialog.askstring("Input", "Academic Year:", parent=root)
            if academic_year is None:
                return
            if academic_year != "":
                break
            messagebox.showwarning("Input needed", "Please enter the Academic Year to proceed.")

        while True:
            semester = simpledialog.askstring("Input", "Semester:", parent=root)
            if semester is None:
                return
            if semester != "":
                break
            messagebox.showwarning("Input needed", "Please enter the Semester to proceed.")

        try:
            sql = """INSERT INTO SERVES
                    (student_num, org_id, role, committee, status, academic_year, semester)
                    VALUES (%s, %s, %s, %s, %s, %s, %s)"""
            cursor.execute(sql, (student_num, org_id, role, committee, status, academic_year, semester))
            conn.commit()
            messagebox.showinfo("Success", "Membership record added successfully!")
        except mysql.connector.Error as e:
            messagebox.showerror("Error", f"Failed to add membership record: {e}")
            conn.rollback()

    def DeleteMembership():
        while True:
            student_num = simpledialog.askstring("Input", "Student Number:", parent=root)
            if student_num is None:
                return
            if student_num != "":
                break
            messagebox.showwarning("Input needed", "Please enter the Student Number to proceed.")

        while True:
            org_id = simpledialog.askstring("Input", "Organization ID:", parent=root)
            if org_id is None:
                return
            if org_id != "":
                break
            messagebox.showwarning("Input needed", "Please enter the Organization ID to proceed.")

        confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete membership record for student {student_num} in org {org_id}?")
        if not confirm:
            return

        try:
            cursor.execute("DELETE FROM SERVES WHERE student_num = %s AND org_id = %s", (student_num, org_id))
            conn.commit()
            if cursor.rowcount > 0:
                messagebox.showinfo("Success", "Membership record deleted successfully!")
            else:
                messagebox.showinfo("Info", "No membership record found with that Student Number and Organization ID.")
        except mysql.connector.Error as e:
            messagebox.showerror("Error", f"Failed to delete membership record: {e}")
            conn.rollback()


    tk.Button(frame, text="View All Members",  bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
              command=ViewAllMembers).grid(row=0, column=0, padx=10, pady=5, sticky="ew")

    tk.Button(frame, text="Add Member",  bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
              command=AddMember).grid(row=1, column=0, padx=10, pady=5, sticky="ew")

    tk.Button(frame, text="Update Member",  bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
              command=UpdateMember).grid(row=2, column=0, padx=10, pady=5, sticky="ew")

    tk.Button(frame, text="Delete Member",  bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
              command=DeleteMember).grid(row=3, column=0, padx=10, pady=5, sticky="ew")

    tk.Button(frame, text="View All Organizations",  bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
              command=ViewAllOrg).grid(row=0, column=1, padx=10, pady=5, sticky="ew")

    tk.Button(frame, text="Add Organization",  bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
              command=AddOrg).grid(row=1, column=1, padx=10, pady=5, sticky="ew")

    tk.Button(frame, text="Delete Organization",  bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
              command=DeleteOrg).grid(row=2, column=1, padx=10, pady=5, sticky="ew")

    
    tk.Button(frame, text="View All Fees",  bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
              command=ViewAllFee).grid(row=0, column=2, padx=10, pady=5, sticky="ew")

    tk.Button(frame, text="Add Fee",  bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
              command=AddFee).grid(row=1, column=2, padx=10, pady=5, sticky="ew")

    tk.Button(frame, text="Delete Fee",  bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
              command=DeleteFee).grid(row=2, column=2, padx=10, pady=5, sticky="ew")

    
    tk.Button(frame, text="View All Memberships",  bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
              command=ViewAllServes).grid(row=0, column=3, padx=10, pady=5, sticky="ew")

    

    tk.Button(frame, text="Add Membership Record",  bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
              command=AddMembership).grid(row=1, column=3, padx=10, pady=5, sticky="ew")

    tk.Button(frame, text="Delete Membership Record",  bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
              command=DeleteMembership).grid(row=2, column=3, padx=10, pady=5, sticky="ew")

    root.mainloop()


if __name__ == "__main__":
    UI()
