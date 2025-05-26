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
    root.geometry("1080x720")
    root.configure(bg="#FAFCFF")

    buttonbackground = "#A8D0FF"
    buttonfont = "black"
    buttonclickedactive = "#FFD0F6"

    def show_login_screen(root):
        # clear root
        for widget in root.winfo_children():
            widget.destroy()
        show_login_register()

    def show_login_register():
        for widget in root.winfo_children():
            widget.destroy()

        tk.Label(root, text="Welcome to Membership System", bg="#FAFCFF", fg="black", font=("Arial", 18)).pack(pady=50)

        tk.Label(root, text="Username", bg="#FAFCFF", fg="black", font=("Arial", 12)).pack()
        entry_user = tk.Entry(root)
        entry_user.pack()

        tk.Label(root, text="Password", bg="#FAFCFF", fg="black", font=("Arial", 12)).pack()
        entry_pass = tk.Entry(root, show='*')
        entry_pass.pack()

        def login():
            username = entry_user.get()
            password = entry_pass.get()

            #check for matches in organization table
            cursor.execute("SELECT org_id FROM organization WHERE org_username=%s AND org_password=%s", (username, password))
            org_result = cursor.fetchone()

            if org_result:
                org_id = org_result[0]
                launch_org_dashboard(org_id)
                return

            #check for matches in member table
            cursor.execute("SELECT student_num FROM member WHERE member_username=%s AND member_password=%s", (username, password))
            member_result = cursor.fetchone()

            if member_result:
                student_num = member_result[0]
                launch_member_dashboard(student_num)
                return

            #if neither found
            messagebox.showerror("Login Failed", "Invalid credentials.")


        #add org to be called in registration
        def AddOrg():
            add_window = tk.Toplevel(root)
            add_window.title("Add Organization")
            add_window.geometry("300x300")
            add_window.grab_set()  # Make this window modal

            tk.Label(add_window, text="Organization ID", font=("Arial", 12)).pack(pady=5)
            entry_org_id = tk.Entry(add_window)
            entry_org_id.pack()

            tk.Label(add_window, text="Organization Username", font=("Arial", 12)).pack(pady=5)
            entry_username = tk.Entry(add_window)
            entry_username.pack()

            tk.Label(add_window, text="Password", font=("Arial", 12)).pack(pady=5)
            entry_password = tk.Entry(add_window, show="*")
            entry_password.pack()

            tk.Label(add_window, text="Organization Name", font=("Arial", 12)).pack(pady=5)
            entry_org_name = tk.Entry(add_window)
            entry_org_name.pack()

            def submit():
                org_id = entry_org_id.get().strip()
                username = entry_username.get().strip()
                password = entry_password.get().strip()
                org_name = entry_org_name.get().strip()

                if not org_id or not username or not password or not org_name:
                    messagebox.showwarning("Missing Input", "All fields are required.")
                    return

                try:
                    cursor.execute(
                        "INSERT INTO organization (org_id, org_name, org_username, org_password) VALUES (%s, %s, %s, %s)",
                        (org_id, org_name, username, password)
                    )
                    conn.commit()
                    messagebox.showinfo("Success", "Organization added successfully!")
                    add_window.destroy()  # close the window after success
                except mysql.connector.IntegrityError:
                    messagebox.showerror("Error", "Organization ID or Username already exists.")
                    conn.rollback()
                except mysql.connector.Error as e:
                    messagebox.showerror("Database Error", f"Failed to add organization: {e}")
                    conn.rollback()

            tk.Button(add_window, text="Submit", font=("Arial, 12"), command=submit).pack(pady=20)

        def AddMember():
            add_window = tk.Toplevel(root)
            add_window.title("Add Organization")
            add_window.geometry("400x600")
            add_window.grab_set()  # Make this window modal

            #dictionary for storing text input fields
            entries = {}  

            #labels and field names
            row = 0

            #student number
            tk.Label(add_window, text="Student Number", font=("Arial, 12")).grid(row=row, column=0, sticky="e", pady=2)
            student_num_entry = tk.Entry(add_window)
            student_num_entry.grid(row=row, column=1, pady=2)
            entries["Student Number"] = student_num_entry
            row += 1

            #username
            tk.Label(add_window, text="Username", font=("Arial, 12")).grid(row=row, column=0, sticky="e", pady=2)
            username_entry = tk.Entry(add_window)
            username_entry.grid(row=row, column=1, pady=2)
            entries["Username"] = username_entry
            row += 1

            #password (hidden with *)
            tk.Label(add_window, text="Password", font=("Arial, 12")).grid(row=row, column=0, sticky="e", pady=2)
            password_entry = tk.Entry(add_window, show="*")
            password_entry.grid(row=row, column=1, pady=2)
            entries["Password"] = password_entry
            row += 1

            #first name
            tk.Label(add_window, text="First Name", font=("Arial, 12")).grid(row=row, column=0, sticky="e", pady=2)
            fname_entry = tk.Entry(add_window)
            fname_entry.grid(row=row, column=1, pady=2)
            entries["First Name"] = fname_entry
            row += 1

            #middle name (optional)
            tk.Label(add_window, text="Middle Name (optional)", font=("Arial, 12")).grid(row=row, column=0, sticky="e", pady=2)
            mname_entry = tk.Entry(add_window)
            mname_entry.grid(row=row, column=1, pady=2)
            entries["Middle Name (optional)"] = mname_entry
            row += 1

            #last name
            tk.Label(add_window, text="Last Name", font=("Arial, 12")).grid(row=row, column=0, sticky="e", pady=2)
            lname_entry = tk.Entry(add_window)
            lname_entry.grid(row=row, column=1, pady=2)
            entries["Last Name"] = lname_entry
            row += 1

            #course
            tk.Label(add_window, text="Course", font=("Arial, 12")).grid(row=row, column=0, sticky="e", pady=2)
            course_entry = tk.Entry(add_window)
            course_entry.grid(row=row, column=1, pady=2)
            entries["Course"] = course_entry
            row += 1

            #sex (M/F)
            tk.Label(add_window, text="Sex (M/F)", font=("Arial, 12")).grid(row=row, column=0, sticky="e", pady=2)
            sex_entry = tk.Entry(add_window)
            sex_entry.grid(row=row, column=1, pady=2)
            entries["Sex (M/F)"] = sex_entry
            row += 1

            #submit input to create member
            def submit_member():
                #gets the input without trailing spaces
                data = {} #stores user input {field: input}
                for key in entries:
                    data[key] = entries[key].get().strip()

                #make sure required fields are filled
                required_fields = ["Student Number", "Username", "Password", "First Name", "Last Name", "Course", "Sex (M/F)"]
                for field in required_fields:
                    if data[field] == "":
                        messagebox.showwarning("Missing Input", f"{field} is required.")
                        return

                #validate sex input
                sex = data["Sex (M/F)"].upper()
                if sex not in ["M", "F"]:
                    messagebox.showwarning("Invalid Input", "Sex must be 'M' or 'F'.")
                    return

                #if reached here, no error, add new member
                try:
                    sql = """INSERT INTO MEMBER 
                        (student_num, member_username, member_password, fname, mname, lname, course, sex) 
                        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"""
                    cursor.execute(sql, (
                        data["Student Number"], data["Username"], data["Password"], data["First Name"],
                        data["Middle Name (optional)"], data["Last Name"], data["Course"], sex))
                    conn.commit()
                    messagebox.showinfo("Success", "Member added successfully!")

                    #clear all fields
                    for entry in entries.values():
                        entry.delete(0, tk.END)

                except mysql.connector.Error as e:
                    messagebox.showerror("Database Error", "Failed to add member: " + str(e))
                    conn.rollback()

            #submit button
            tk.Button(add_window, text="Submit", font=("Arial, 12"), command=submit_member).grid(row=row, column=0, columnspan=2, pady=10)

        tk.Button(root, text="Login", font=("Arial, 12"), command=login, bg=buttonbackground, fg=buttonfont).pack(pady=10)
        tk.Button(root, text="Register as Organization", font=("Arial, 12"), command=AddOrg, bg=buttonbackground, fg=buttonfont).pack(pady=5)
        tk.Button(root, text="Register as Member", font=("Arial, 12"), command=AddMember, bg=buttonbackground, fg=buttonfont).pack(pady=5)

    #ORG VIEW
    def launch_org_dashboard(org_id):
        for widget in root.winfo_children():
            widget.destroy()
        root.configure(bg="#FAFCFF")

        # Sidebar and content layout
        sidebar = tk.Frame(root, bg="#FFE8FB", width=200)
        sidebar.pack(side="left", fill="y")

        content = tk.Frame(root, bg="#FAFCFF")
        content.pack(side="right", fill="both", expand=True)

        #clear and load content into right panel
        def load_content(view_func, *args):
            for widget in content.winfo_children():
                widget.destroy()
            tk.Label(content, text=f"Organization Dashboard - {org_id}", bg="#FAFCFF", font=("Arial", 16)).pack(pady=20)
            view_func(*args)

        #each content view as a function
        def view_all_members(content, org_id):
            ViewAllMembers(content, org_id)  

        def view_all_fees(content, org_id):
            ViewAllFee(content, org_id)

        def add_fee(content, org_id):
            AddFee(content, org_id)

        def delete_fee(content, org_id):
            DeleteFee(content, org_id)

        def view_all_memberships(content, org_id):
            ViewAllServes(content, org_id)

        def add_membership(content, org_id):
            AddMembership(content, org_id)

        def delete_membership(content, org_id):
            DeleteMembership(content, org_id)


        def add_sidebar_button(text, func, *args):
            tk.Button(sidebar, text=text, font=("Arial", 11), bg=buttonbackground, fg=buttonfont,
                    activebackground=buttonclickedactive, relief="flat", anchor="w",
                    command=lambda: load_content(func, *args)).pack(fill="x", padx=10, pady=2)


        # add all buttons
        add_sidebar_button("View All Members", view_all_members, content, org_id)
        add_sidebar_button("View All Fees", view_all_fees, content, org_id)
        add_sidebar_button("Add Fee", add_fee, content, org_id)
        add_sidebar_button("Delete Fee", delete_fee, content, org_id)
        add_sidebar_button("View All Memberships", view_all_memberships, content, org_id)
        add_sidebar_button("Add Membership Record", add_membership, content, org_id)
        add_sidebar_button("Delete Membership Record", delete_membership, content, org_id)

        def logout():
            for widget in root.winfo_children():
                widget.destroy()
            show_login_screen(root)

        tk.Button(sidebar, text="Logout", font=("Arial", 11), bg="#FFCCCC", fg="black",
                activebackground="#FF9999", relief="flat",
                command=logout).pack(side="bottom", fill="x", padx=10, pady=10)


        #default view
        load_content(view_all_members, content, org_id)


    #MEMBER VIEW
    def launch_member_dashboard(student_num):
        for widget in root.winfo_children():
            widget.destroy()
        root.configure(bg="#FAFCFF")

        # sidebar and content layout
        sidebar = tk.Frame(root, bg="#FFE8FB", width=200)
        sidebar.pack(side="left", fill="y")

        content = tk.Frame(root, bg="#FAFCFF")
        content.pack(side="right", fill="both", expand=True)

        def update_member(content, student_num):
            UpdateMember(content, student_num)

        #clear and load content into right panel
        def load_content(view_func, *args):
            for widget in content.winfo_children():
                widget.destroy()
            tk.Label(root, text=f"Member Dashboard - {student_num}", bg="#FAFCFF", font=("Arial", 16)).pack(pady=20)
            view_func(*args)

        def add_sidebar_button(text, func, *args):
            tk.Button(sidebar, text=text, font=("Arial", 11), bg=buttonbackground, fg=buttonfont,
                    activebackground=buttonclickedactive, relief="flat", anchor="w",
                    command=lambda: load_content(func, *args)).pack(fill="x", padx=10, pady=2)

        add_sidebar_button("Update Member", update_member, content, student_num)

        def logout():
            for widget in root.winfo_children():
                widget.destroy()
            show_login_screen(root)

        tk.Button(sidebar, text="Logout", font=("Arial", 11), bg="#FFCCCC", fg="black",
                activebackground="#FF9999", relief="flat",
                command=logout).pack(side="bottom", fill="x", padx=10, pady=10)

    # show login/register at start
    show_login_register()


    # modify to show only for specific org
    def ViewAllMembers(content_frame, org_id):
        for widget in content_frame.winfo_children():
            widget.destroy()

        sql = """
        SELECT m.student_num, m.member_username, m.fname, m.mname, m.lname, m.course, m.sex
        FROM MEMBER m
        JOIN SERVES s ON m.student_num = s.student_num
        WHERE s.org_id = %s
        """
        cursor.execute(sql, (org_id,))
        rows = cursor.fetchall()

        if not rows:
            messagebox.showinfo("Members", "No members found.")
            return

        header = f"{'Student Number':<15} | {'Username':<15} | {'Name':<25} | {'Course':<10} | {'Sex':<5}\n"
        separator = "-" * len(header) + "\n"
        display = header + separator

        for r in rows:
            full_name = f"{r[2]} {r[3] or ''} {r[4]}"
            display += f"{r[0]:<15} | {r[1]:<15} | {full_name:<25} | {r[5]:<10} | {r[6]:<5}\n"

        text_widget = tk.Text(content_frame, wrap='none', height=20, width=80)
        text_widget.insert('1.0', display)
        text_widget.configure(state='disabled', font=('Courier New', 10))
        text_widget.pack(fill='both', expand=True)


    # modify to show only for specific org
    def ViewAllFee(content_frame, org_id):
        for widget in content_frame.winfo_children():
            widget.destroy()

        sql = """
        SELECT fee_id, description, amount, date_paid, payment_deadline, student_num, org_id
        FROM FEE
        WHERE org_id = %s
        """
        cursor.execute(sql, (org_id,))
        rows = cursor.fetchall()

        if not rows:
            messagebox.showinfo("Fees", "No fees found.")
            return

        header = f"{'Fee ID':<8} | {'Description':<25} | {'Amount':<8} | {'Date Paid':<12} | {'Deadline':<12} | {'Student Number':<15} | {'Org ID':<10}\n"
        separator = "-" * len(header) + "\n"
        display = header + separator

        for r in rows:
            display += f"{str(r[0]):<8} | {str(r[1]):<25} | {str(r[2]):<8} | {str(r[3]):<12} | {str(r[4]):<12} | {str(r[5]):<15} | {str(r[6]):<10}\n"

        text_widget = tk.Text(content_frame, wrap='none', height=20, width=90)
        text_widget.insert('1.0', display)
        text_widget.configure(state='disabled', font=('Courier New', 10))
        text_widget.pack(fill='both', expand=True)

    # modify to show only for specific org
    def ViewAllServes(content_frame, org_id):
        for widget in content_frame.winfo_children():
            widget.destroy()

        sql = """
        SELECT student_num, org_id, role, committee, status, academic_year, academic_sem
        FROM SERVES
        WHERE org_id = %s
        """
        cursor.execute(sql, (org_id,))
        rows = cursor.fetchall()

        if not rows:
            messagebox.showinfo("Membership Records", "No membership records found.")
            return

        header = f"{'Student Number':<15} | {'Org ID':<15} | {'Role':<15} | {'Committee':<15} | {'Status':<10} | {'Academic Year':<12} | {'Semester':<8}\n"
        separator = "-" * len(header) + "\n"
        display = header + separator

        for r in rows:
            display += f"{str(r[0]):<15} | {str(r[1]):<15} | {str(r[2]):<15} | {str(r[3]):<15} | {str(r[4]):<10} | {str(r[5]):<12} | {str(r[6]):<8}\n"

        text_widget = tk.Text(content_frame, wrap='none', height=20, width=100)
        text_widget.insert('1.0', display)
        text_widget.configure(state='disabled', font=('Courier New', 10))
        text_widget.pack(fill='both', expand=True)

    def DeleteFee(content_frame, org_id):
        for widget in content_frame.winfo_children():
            widget.destroy()

        tk.Label(content_frame, text="Fee ID to Delete").grid(row=0, column=0, sticky="e", pady=2)
        fee_id_entry = tk.Entry(content_frame)
        fee_id_entry.grid(row=0, column=1, pady=2)

        def confirm_delete():
            fee_id = fee_id_entry.get().strip()
            if not fee_id:
                messagebox.showwarning("Input needed", "Please enter the Fee ID to proceed.")
                return
            
            #check if fee exists for the given org_id
            cursor.execute("SELECT * FROM FEE WHERE fee_id = %s AND org_id = %s", (fee_id, org_id))
            fee = cursor.fetchone()
            if not fee:
                messagebox.showinfo("Info", f"No fee found with ID '{fee_id}' for your organization.")
                return

            confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete fee {fee_id}?")
            if not confirm:
                return

            try:
                cursor.execute("DELETE FROM FEE WHERE fee_id = %s AND org_id = %s", (fee_id, org_id))
                conn.commit()
                if cursor.rowcount > 0:
                    messagebox.showinfo("Success", "Fee deleted successfully!")
                    fee_id_entry.delete(0, tk.END)
                else:
                    messagebox.showinfo("Info", "No fee found with that ID.")
            except mysql.connector.Error as e:
                messagebox.showerror("Error", f"Failed to delete fee: {e}")
                conn.rollback()

        tk.Button(content_frame, text="Delete", command=confirm_delete).grid(row=1, column=0, columnspan=2, pady=10)

        


    # def DeleteOrg():
        # while True:
        #     org_id = simpledialog.askstring("Input", "Organization ID to delete:", parent=root)
        #     if org_id is None:
        #         return
        #     if org_id != "":
        #         break
        #     messagebox.showwarning("Input needed", "Please enter the Organization ID to proceed.")

        # confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete organization {org_id}?")
        # if not confirm:
        #     return

        # try:
        #     cursor.execute("DELETE FROM ORGANIZATION WHERE org_id = %s", (org_id,))
        #     conn.commit()
        #     if cursor.rowcount > 0:
        #         messagebox.showinfo("Success", "Organization deleted successfully!")
        #     else:
        #         messagebox.showinfo("Info", "No organization found with that ID.")
        # except mysql.connector.Error as e:
        #     messagebox.showerror("Error", f"Failed to delete organization: {e}")
        #     conn.rollback()

 

    def ValidateDate(date_text):
        try:
            datetime.strptime(date_text, "%Y-%m-%d")
            return True
        except ValueError:
            return False


    def AddFee(content_frame, org_id):
        #clear UI
        for widget in content_frame.winfo_children():
            widget.destroy()

        #dictionary for storing text input fields
        entries = {}  

        #labels and field names
        row = 0

        #fee id
        tk.Label(content_frame, text="Fee ID").grid(row=row, column=0, sticky="e", pady=2)
        fee_id_entry = tk.Entry(content_frame)
        fee_id_entry.grid(row=row, column=1, pady=2)
        entries["Fee ID"] = fee_id_entry
        row += 1

        #fee description
        tk.Label(content_frame, text="Fee Description").grid(row=row, column=0, sticky="e", pady=2)
        fee_description_entry = tk.Entry(content_frame)
        fee_description_entry.grid(row=row, column=1, pady=2)
        entries["Fee Description"] = fee_description_entry
        row += 1

        #fee amount
        tk.Label(content_frame, text="Fee Amount (numeric)").grid(row=row, column=0, sticky="e", pady=2)
        fee_amount_entry = tk.Entry(content_frame)
        fee_amount_entry.grid(row=row, column=1, pady=2)
        entries["Fee Amount"] = fee_amount_entry
        row += 1

        #date paid
        tk.Label(content_frame, text="Date Paid (YYYY-MM-DD)").grid(row=row, column=0, sticky="e", pady=2)
        date_paid_entry = tk.Entry(content_frame)
        date_paid_entry.grid(row=row, column=1, pady=2)
        entries["Date Paid"] = date_paid_entry
        row += 1

        #payment deadline
        tk.Label(content_frame, text="Payment Deadline (YYYY-MM-DD)").grid(row=row, column=0, sticky="e", pady=2)
        payment_deadline_entry = tk.Entry(content_frame)
        payment_deadline_entry.grid(row=row, column=1, pady=2)
        entries["Payment Deadline"] = payment_deadline_entry
        row += 1

        #student number
        tk.Label(content_frame, text="Student Number").grid(row=row, column=0, sticky="e", pady=2)
        student_num_entry = tk.Entry(content_frame)
        student_num_entry.grid(row=row, column=1, pady=2)
        entries["Student Number"] = student_num_entry
        row += 1

        #submit input to create fee
        def submit_fee():
            #gets the input without trailing spaces
            data = {} #stores user input {field: input}
            for key in entries:
                data[key] = entries[key].get().strip()

            #make sure fee id is filled
            if data["Fee ID"] == "":
                messagebox.showwarning("Missing Input, Fee ID is required.")
                return
            
            #make sure fee amount is filled
            if data["Fee Amount"] == "":
                messagebox.showwarning("Missing Input, Fee Amount is required.")
                return
            #make sure fee is valid
            try:
                fee_amount = float(data["Fee Amount"])
            except ValueError:
                messagebox.showerror("Error", "Invalid fee amount. Please enter a numeric value.")
                return

            #validate date paid
            date_paid = data["Date Paid"] 
            if date_paid != "" and not ValidateDate(date_paid):
                messagebox.showerror("Error", "Invalid date format for Date Paid. Please enter YYYY-MM-DD.")
                return
            
            deadline = data["Payment Deadline"]
            if deadline != "" and not ValidateDate(deadline):
                messagebox.showerror("Error", "Invalid date format for Payment Deadline. Please enter YYYY-MM-DD.")
                return 
            
            student_num = data["Student Number"]

            if student_num == "":
                messagebox.showwarning("Missing Input", "Student Number is required.")
                return

            #check if Student Number exists
            cursor.execute("SELECT 1 FROM MEMBER WHERE student_num = %s", (student_num,))
            student_exists = cursor.fetchone()

            if not student_exists:
                messagebox.showerror("Error", "Student Number does not exist.")
                return

            #if reached here, no error, add new fee
            date_paid = None if data["Date Paid"] == "" else datetime.strptime(data["Date Paid"], "%Y-%m-%d")
            deadline = None if data["Payment Deadline"] == "" else datetime.strptime(data["Payment Deadline"], "%Y-%m-%d")
            fee_id = data["Fee ID"]
            fee_description = data["Fee Description"] if data["Fee Description"] != "" else None

            try:
                sql = """INSERT INTO FEE (fee_id, fee_description, fee_amount, date_paid, deadline, student_num, org_id)
                        VALUES (%s, %s, %s, %s, %s, %s, %s)"""
                cursor.execute(sql, (fee_id, fee_description, fee_amount, date_paid, deadline, student_num, org_id))
                conn.commit()
                messagebox.showinfo("Success", "Fee added successfully!")
            except mysql.connector.Error as e:
                messagebox.showerror("Error", f"Failed to add fee: {e}")
                conn.rollback()

        #button to confirm and add fee
        tk.Button(content_frame, text="Submit", font=("Arial, 12"), command=submit_fee).grid(row=row, column=0, columnspan=2, pady=10)

    def AddMembership(content_frame, org_id):
        for widget in content_frame.winfo_children():
            widget.destroy()

        entries = {}
        row = 0

        # student number
        tk.Label(content_frame, text="Student Number").grid(row=row, column=0, sticky="e", pady=2)
        student_num_entry = tk.Entry(content_frame)
        student_num_entry.grid(row=row, column=1, pady=2)
        entries["Student Number"] = student_num_entry
        row += 1

        # role
        tk.Label(content_frame, text="Role").grid(row=row, column=0, sticky="e", pady=2)
        role_entry = tk.Entry(content_frame)
        role_entry.grid(row=row, column=1, pady=2)
        entries["Role"] = role_entry
        row += 1

        # committee
        tk.Label(content_frame, text="Committee").grid(row=row, column=0, sticky="e", pady=2)
        committee_entry = tk.Entry(content_frame)
        committee_entry.grid(row=row, column=1, pady=2)
        entries["Committee"] = committee_entry
        row += 1

        # status
        tk.Label(content_frame, text="Status (Active/Inactive/Expelled/Suspended/Alumni)").grid(row=row, column=0, sticky="e", pady=2)
        status_entry = tk.Entry(content_frame)
        status_entry.grid(row=row, column=1, pady=2)
        entries["Status"] = status_entry
        row += 1

        # academic year
        tk.Label(content_frame, text="Academic Year (e.g. 2024-2025)").grid(row=row, column=0, sticky="e", pady=2)
        acad_year_entry = tk.Entry(content_frame)
        acad_year_entry.grid(row=row, column=1, pady=2)
        entries["Academic Year"] = acad_year_entry
        row += 1

        # semester
        tk.Label(content_frame, text="Semester (1st/2nd/Midyear)").grid(row=row, column=0, sticky="e", pady=2)
        sem_entry = tk.Entry(content_frame)
        sem_entry.grid(row=row, column=1, pady=2)
        entries["Semester"] = sem_entry
        row += 1

        def submit_membership():
            data = {k: e.get().strip() for k, e in entries.items()}

            # validate required
            for field in entries:
                if not data[field]:
                    messagebox.showwarning("Missing Input", f"{field} is required.")
                    return

            # validate status and semester enums
            valid_status = ["Active", "Inactive", "Expelled", "Suspended", "Alumni"]
            valid_sem = ["1st", "2nd", "Midyear"]

            if data["Status"] not in valid_status:
                messagebox.showwarning("Invalid Input", "Invalid status. Must be one of: " + ", ".join(valid_status))
                return

            if data["Semester"] not in valid_sem:
                messagebox.showwarning("Invalid Input", "Invalid semester. Must be one of: " + ", ".join(valid_sem))
                return

            try:
                sql = """INSERT INTO SERVES 
                        (student_num, org_id, role, committee, status, academic_year, academic_sem)
                        VALUES (%s, %s, %s, %s, %s, %s, %s)"""
                cursor.execute(sql, (
                    data["Student Number"], org_id, data["Role"], data["Committee"],
                    data["Status"], data["Academic Year"], data["Semester"]
                ))
                conn.commit()
                messagebox.showinfo("Success", "Membership record added successfully!")

                for entry in entries.values():
                    entry.delete(0, tk.END)

            except mysql.connector.Error as e:
                messagebox.showerror("Database Error", f"Failed to add membership record: {e}")
                conn.rollback()

        tk.Button(content_frame, text="Submit", font=("Arial, 12"), command=submit_membership).grid(row=row, column=0, columnspan=2, pady=10)

    def DeleteMembership(content_frame, org_id):
        for widget in content_frame.winfo_children():
            widget.destroy()

        tk.Label(content_frame, text="Student Number").grid(row=0, column=0, sticky="e", pady=2)
        student_num_entry = tk.Entry(content_frame)
        student_num_entry.grid(row=0, column=1, pady=2)

        def confirm_delete():
            student_num = student_num_entry.get().strip()
            if not student_num:
                messagebox.showwarning("Missing Input", "Student Number is required.")
                return

            confirm = messagebox.askyesno("Confirm Delete", f"Delete membership for student {student_num} in org {org_id}?")
            if not confirm:
                return

            try:
                sql = "DELETE FROM SERVES WHERE student_num = %s AND org_id = %s"
                cursor.execute(sql, (student_num, org_id))
                conn.commit()
                if cursor.rowcount > 0:
                    messagebox.showinfo("Success", "Membership record deleted.")
                else:
                    messagebox.showinfo("Not Found", "No matching record found.")
            except mysql.connector.Error as e:
                messagebox.showerror("Database Error", f"Failed to delete membership record: {e}")
                conn.rollback()

        tk.Button(content_frame, text="Delete", command=confirm_delete).grid(row=1, column=0, columnspan=2, pady=10)

    #function for editing membership record, ask for member student num, fetch the modify
    def UpdateMembership(content_frame, org_id):
        pass   

    #for changing member information
    def UpdateMember(content_frame, student_num): 
        # clear UI
        for widget in content_frame.winfo_children():
            widget.destroy()

        # fetch member details based on their own student number
        cursor.execute("SELECT * FROM MEMBER WHERE student_num = %s", (student_num,))
        member = cursor.fetchone()

        if member is None:
            messagebox.showerror("Not Found", "Your member record was not found.")
            return

        # show editable form
        labels = [
            "Username", "Password", "First Name",
            "Middle Name", "Last Name", "Course", "Sex (M/F)"
        ]
        entries = {}

        row = 0
        for label in labels:
            tk.Label(content_frame, text=label).grid(row=row, column=0, pady=2)
            entry = tk.Entry(content_frame, show="*" if "Password" in label else None)
            entry.insert(0, member[row + 1])  # offset by 1 because member[0] is student_num
            entry.grid(row=row, column=1, pady=2)
            entries[label] = entry
            row += 1

        # function to save updated data
        def submit_update():
            data = {}
            for key in entries:
                data[key] = entries[key].get().strip()

            sex = data["Sex (M/F)"].upper()
            if sex not in ["M", "F"]:
                messagebox.showwarning("Input Error", "Sex must be M or F.")
                return

            try:
                cursor.execute("""
                    UPDATE MEMBER 
                    SET member_username=%s, member_password=%s, fname=%s, mname=%s, lname=%s, course=%s, sex=%s
                    WHERE student_num=%s
                """, (
                    data["Username"], data["Password"], data["First Name"], data["Middle Name"],
                    data["Last Name"], data["Course"], sex, student_num
                ))
                conn.commit()
                messagebox.showinfo("Success", "Your information was updated successfully.")
            except mysql.connector.Error as e:
                messagebox.showerror("Error", f"Update failed: {e}")
                conn.rollback()

        tk.Button(content_frame, text="Update", command=submit_update).grid(row=row, column=0, columnspan=2, pady=10)
    #to view all fees of current user
    def ViewMyFees(content_frame, student_num):
        pass
    #to view all roles of current user
    def ViewMyRoles(content_frame, student_num):
        pass


    #=================TO DO=====================
    #create function for exec members for viewing only
    #all the reports generated (as asked in the specs) should have a button
   
        


    root.mainloop()


if __name__ == "__main__":
    UI()
