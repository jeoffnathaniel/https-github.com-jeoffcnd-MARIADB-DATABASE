import mysql.connector
from datetime import datetime
import tkinter as tk
from tkinter import simpledialog, scrolledtext, messagebox

# Connect once globally, reuse connection and cursor
try:
    conn = mysql.connector.connect(
        host="localhost",
        user="trial",
        password="trialpw",
        database="trial"
    )
    cursor = conn.cursor()
except mysql.connector.Error as err:
    print(f"Error connecting to database: {err}")
    exit(1)


def UI():
    root = tk.Tk()
    root.title("Membership Management System")
    root.geometry("750x600")
    root.configure(bg="#FAFCFF")

    buttonbackground = "#A8D0FF"
    buttonfont = "black"
    buttonclickedactive = "#FFD0F6"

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
            cursor.execute("SELECT org_id FROM members WHERE member_username=%s AND member_password=%s", (username, password))
            member_result = cursor.fetchone()

            if member_result:
                org_id = member_result[0]
                launch_member_dashboard(org_id)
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
                        "INSERT INTO organization (org_id, org_name, username, password) VALUES (%s, %s, %s, %s)",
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

            tk.Button(add_window, text="Submit", command=submit).pack(pady=20)

        tk.Button(root, text="Login", command=login, bg=buttonbackground, fg=buttonfont).pack(pady=10)
        tk.Button(root, text="Register Organization", command=AddOrg, bg=buttonbackground, fg=buttonfont).pack()

    #ORG VIEW
    def launch_org_dashboard(org_id):
        for widget in root.winfo_children():
            widget.destroy()
        tk.Label(root, text=f"Organization Dashboard - {org_id}", bg="#FAFCFF", font=("Arial", 16)).pack(pady=20)
        frame = tk.Frame(root, bg="#FAFCFF")
        frame.pack(pady=30)

        # Member
        tk.Button(frame, text="View All Members", bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
                command=ViewAllMembers).grid(row=0, column=0, padx=10, pady=5, sticky="ew")

        tk.Button(frame, text="Add Member", bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
                command=AddMember).grid(row=1, column=0, padx=10, pady=5, sticky="ew")

        tk.Button(frame, text="Update Member", bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
                command=UpdateMember).grid(row=2, column=0, padx=10, pady=5, sticky="ew")

        tk.Button(frame, text="Delete Member", bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
                command=DeleteMember).grid(row=3, column=0, padx=10, pady=5, sticky="ew")

        # Fee
        tk.Button(frame, text="Add Fee", bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
                command=AddFee).grid(row=1, column=2, padx=10, pady=5, sticky="ew")

        tk.Button(frame, text="Delete Fee", bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
                command=DeleteFee).grid(row=2, column=2, padx=10, pady=5, sticky="ew")

        # Membership 
        tk.Button(frame, text="View All Memberships", bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
                command=ViewAllServes).grid(row=0, column=2, padx=10, pady=5, sticky="ew")

        tk.Button(frame, text="Add Membership Record", bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
                command=AddMembership).grid(row=3, column=2, padx=10, pady=5, sticky="ew")

        tk.Button(frame, text="Delete Membership Record", bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
                command=DeleteMembership).grid(row=4, column=2, padx=10, pady=5, sticky="ew")

        # Queries
        tk.Button(frame, text="View all members by category", bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
                command=report1_select_org).grid(row=0, column=3, padx=10, pady=5, sticky="ew")

        tk.Button(frame, text="Members with unpaid fees for a semester/year", bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
                command=report2).grid(row=1, column=3, padx=10, pady=5, sticky="ew")

        tk.Button(frame, text="Members unpaid fees for all orgs", bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
                command=report3).grid(row=2, column=3, padx=10, pady=5, sticky="ew")

        tk.Button(frame, text="Executive committee members by role/year", bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
                command=report4).grid(row=3, column=3, padx=10, pady=5, sticky="ew")

        tk.Button(frame, text="Members by role (all years, reverse order)", bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
                command=report5).grid(row=4, column=3, padx=10, pady=5, sticky="ew")

        tk.Button(frame, text="Late payments by members in semester/year", bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
                command=report6).grid(row=5, column=3, padx=10, pady=5, sticky="ew")

        tk.Button(frame, text="Active vs inactive member in last given semester", bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
                command=report7).grid(row=6, column=3, padx=10, pady=5, sticky="ew")

        tk.Button(frame, text="Organizations a member serves in with roles", bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
                command=report8).grid(row=7, column=3, padx=10, pady=5, sticky="ew")

        tk.Button(frame, text="Fee payment history for a member in organization", bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
                command=report9).grid(row=8, column=3, padx=10, pady=5, sticky="ew")

        tk.Button(frame, text="Members in the organization for a specific year/semester", bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive,
                command=report10).grid(row=9, column=3, padx=10, pady=5, sticky="ew")

                
        
    #MEMBER VIEW
    def launch_member_dashboard(org_id):
        #clear UI
        for widget in root.winfo_children():
            widget.destroy()
        tk.Label(root, text=f"Member Dashboard - {org_id}", bg="#FAFCFF", font=("Arial", 16)).pack(pady=20)
        #put the buttons for viewing member-specific information here

    # show login/register at start
    show_login_register()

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

    #modify to show only for specific org
    def ViewAllMembers(org_id):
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


    #modify to show only for specific org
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

    #modify to show only for specific org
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


   


    # def DeleteOrg():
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


    def run_query(query, params=()):
        """
        Executes a query and returns formatted string results or error.
        Uses global conn and cursor.
        """
        try:
            cursor.execute(query, params)
            rows = cursor.fetchall()
            columns = [desc[0] for desc in cursor.description]

            if not rows:
                return "No results found."

            output = '\t'.join(columns) + '\n' + '-' * 80 + '\n'
            for row in rows:
                output += '\t'.join(str(r) if r is not None else '' for r in row) + '\n'
            return output

        except mysql.connector.Error as e:
            return f"Database error: {e}"
        except Exception as e:
            return f"Error: {e}"


    def display_result(text):
        """
        Opens a new window to display the query result text in a scrollable text box.
        """
        result_window = tk.Toplevel(root)
        result_window.title("Report Result")
        text_area = scrolledtext.ScrolledText(result_window, width=100, height=30)
        text_area.pack(fill=tk.BOTH, expand=True)
        text_area.insert(tk.END, text)
        text_area.config(state='disabled')

    def report1_select_org():
        try:
            cursor.execute("SELECT org_id FROM ORGANIZATION")
            org_ids = [row[0] for row in cursor.fetchall()]
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load org IDs: {e}")
            return

        if not org_ids:
            messagebox.showinfo("Info", "No organizations found.")
            return

        sel_win = tk.Toplevel(root)
        sel_win.title("Select Organization")

        tk.Label(sel_win, text="Select Organization ID:").pack(pady=10)

        for oid in org_ids:
            btn = tk.Button(sel_win, text=str(oid), command=lambda oid=oid: run_report1(oid, sel_win))
            btn.pack(pady=2)


    def run_report1(org_id, window_to_close):
        window_to_close.destroy()
        query = """
        SELECT m.student_num, m.fname, m.lname, s.role, s.status, m.sex, m.course, s.academic_year, s.committee
        FROM MEMBER m JOIN SERVES s ON m.student_num = s.student_num
        WHERE s.org_id = %s
        ORDER BY s.role, s.status, m.sex, m.course, s.academic_year
        """
        result = run_query(query, (org_id,))
        display_result(result)


    def select_from_list(title, prompt, options, callback):
        """
        Popup window with buttons for each option.
        When user clicks a button, calls callback(selected_option).
        """
        win = tk.Toplevel(root)
        win.title(title)
        tk.Label(win, text=prompt).pack(pady=10)
        
        for opt in options:
            btn = tk.Button(win, text=str(opt), width=30,
                            command=lambda opt=opt: (callback(opt), win.destroy()))
            btn.pack(pady=2)
            
    def get_org_ids(callback):
        try:
            cursor.execute("SELECT org_id FROM ORGANIZATION")
            org_ids = [row[0] for row in cursor.fetchall()]
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load org IDs: {e}")
            return
        if not org_ids:
            messagebox.showinfo("Info", "No organizations found.")
            return
        select_from_list("Select Organization", "Choose Organization ID:", org_ids, callback)
        
    def get_academic_years(callback):
        # Example: fetch distinct academic years from SERVES table
        try:
            cursor.execute("SELECT DISTINCT academic_year FROM SERVES ORDER BY academic_year DESC")
            years = [row[0] for row in cursor.fetchall()]
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load academic years: {e}")
            return
        if not years:
            messagebox.showinfo("Info", "No academic years found.")
            return
        select_from_list("Select Academic Year", "Choose Academic Year:", years, callback)
        
    def get_academic_semesters(callback):
        # You can hardcode or fetch if you have a table for semesters
        semesters = ['1st', '2nd', 'Midyear']
        select_from_list("Select Academic Semester", "Choose Academic Semester:", semesters, callback)


    def report2():
        # Chain selections for org_id -> acad_year -> acad_sem -> then run query
        
        def on_org_selected(org_id):
            def on_year_selected(acad_year):
                def on_sem_selected(acad_sem):
                    query = """
                    SELECT m.student_num, m.fname, m.lname, s.role, s.academic_year, s.academic_sem
                    FROM SERVES s
                    JOIN MEMBER m ON s.student_num = m.student_num
                    LEFT JOIN FEE f ON m.student_num = f.student_num AND f.org_id = s.org_id AND f.date_paid IS NOT NULL
                    WHERE s.org_id = %s AND s.academic_year = %s AND s.academic_sem = %s AND f.fee_id IS NULL
                    ORDER BY m.lname, m.fname
                    """
                    result = run_query(query, (org_id, acad_year, acad_sem))
                    display_result(result)
                get_academic_semesters(on_sem_selected)
            get_academic_years(on_year_selected)
        get_org_ids(on_org_selected)



    # 3. View a member’s unpaid fees for all their orgs
    def report3():
        studno = simpledialog.askstring("Input", "Enter member's student number:")
        if not studno:
            return
        query = """
        SELECT f.org_id, s.academic_year, s.academic_sem, f.amount, f.payment_deadline
        FROM FEE f
        JOIN SERVES s ON f.student_num = s.student_num AND f.org_id = s.org_id
        WHERE f.student_num = %s
        AND f.date_paid IS NULL
        """
        result = run_query(query, (studno,))
        display_result(result)


    # 4. View all executive committee members of a given org and academic year with specific roles
    def report4():
        org_id = simpledialog.askstring("Input", "Enter organization ID:")
        acad_year = simpledialog.askstring("Input", "Enter academic year (e.g. 2024-2025):")
        exec_roles = simpledialog.askstring("Input", "Enter executive roles (comma separated, e.g. President,Vice President):")
        if not (org_id and acad_year and exec_roles):
            return
        roles_list = [role.strip() for role in exec_roles.split(",")]
        placeholders = ",".join(["%s"] * len(roles_list))
        query = f"""
        SELECT m.student_num, m.fname, m.lname, s.role, s.academic_year
        FROM MEMBER m JOIN SERVES s ON m.student_num = s.student_num
        WHERE s.org_id = %s
        AND s.academic_year = %s
        AND s.role IN ({placeholders})
        """
        params = (org_id, acad_year, *roles_list)
        result = run_query(query, params)
        display_result(result)


    # 5. View all members with a given role (e.g. President) for all academic years in reverse chronological order
    def report5():
        org_id = simpledialog.askstring("Input", "Enter organization ID:")
        role = simpledialog.askstring("Input", "Enter role (e.g. President):")
        if not (org_id and role):
            return
        query = """
        SELECT m.student_num, m.fname, m.lname, s.academic_year
        FROM MEMBER m JOIN SERVES s ON m.student_num = s.student_num
        WHERE s.org_id = %s
        AND s.role = %s
        ORDER BY s.academic_year DESC
        """
        result = run_query(query, (org_id, role))
        display_result(result)


    # 6. View all late payments made by members of a given org for a semester & academic year
    def report6():
        org_id = simpledialog.askstring("Input", "Enter organization ID:")
        acad_sem = simpledialog.askstring("Input", "Enter academic semester (1st, 2nd, Midyear):")
        acad_year = simpledialog.askstring("Input", "Enter academic year (e.g. 2024-2025):")
        if not (org_id and acad_sem and acad_year):
            return
        query = """
        SELECT m.student_num, m.fname, m.lname, f.amount, f.date_paid, f.payment_deadline
        FROM MEMBER m
        JOIN FEE f ON m.student_num = f.student_num
        WHERE f.org_id = %s
        AND f.academic_sem = %s
        AND f.academic_year = %s
        AND f.date_paid > f.payment_deadline
        """
        result = run_query(query, (org_id, acad_sem, acad_year))
        display_result(result)


    # 7. View percentage of active vs inactive members of an org for last n semesters
    def report7():
        org_id = simpledialog.askstring("Input", "Enter organization ID:")
        n_semesters = simpledialog.askinteger("Input", "Enter number of recent semesters (positive integer):")
        if not (org_id and n_semesters and n_semesters > 0):
            return

        query = f"""
        WITH recent_semesters AS (
            SELECT DISTINCT academic_year, academic_sem
            FROM SERVES
            WHERE org_id = %s
            ORDER BY academic_year DESC, academic_sem DESC
            LIMIT %s
        )
        SELECT s.status, COUNT(DISTINCT s.student_num) AS member_count
        FROM SERVES s
        JOIN recent_semesters rs ON s.academic_year = rs.academic_year AND s.academic_sem = rs.academic_sem
        WHERE s.org_id = %s
        GROUP BY s.status
        """
        # Note: MySQL doesn't support LIMIT in CTEs prior to 8.0.13 — 
        # If using older version, you might need different approach.
        result = run_query(query, (org_id, n_semesters, org_id))
        display_result(result)


    # 8. View all organizations a member serves in with their roles
    def report8():
        studno = simpledialog.askstring("Input", "Enter member's student number:")
        if not studno:
            return
        query = """
        SELECT o.org_name, s.role, s.status, s.academic_year, s.academic_sem
        FROM ORGANIZATION o
        JOIN SERVES s ON o.org_id = s.org_id
        WHERE s.student_num = %s
        ORDER BY s.academic_year DESC, s.academic_sem DESC
        """
        result = run_query(query, (studno,))
        display_result(result)



    def report9():
        studno = simpledialog.askstring("Input", "Enter member's student number:")
        org_id = simpledialog.askstring("Input", "Enter organization ID:")
        if not (studno and org_id):
            return
        query = """
        SELECT fee_id, description, amount, date_paid, payment_deadline
        FROM FEE
        WHERE student_num = %s AND org_id = %s
        ORDER BY payment_deadline DESC
        """
        result = run_query(query, (studno, org_id))
        display_result(result)



    def report10():
        org_id = simpledialog.askstring("Input", "Enter organization ID:")
        acad_year = simpledialog.askstring("Input", "Enter academic year (e.g. 2024-2025):")
        acad_sem = simpledialog.askstring("Input", "Enter academic semester (1st, 2nd, Midyear):")
        if not (org_id and acad_year and acad_sem):
            return
        query = """
        SELECT m.student_num, m.fname, m.lname, s.role, s.status
        FROM MEMBER m JOIN SERVES s ON m.student_num = s.student_num
        WHERE s.org_id = %s
        AND s.academic_year = %s
        AND s.academic_sem = %s
        ORDER BY m.lname, m.fname
        """
        result = run_query(query, (org_id, acad_year, acad_sem))
        display_result(result)


    root.mainloop()

if __name__ == "__main__":
    UI()

