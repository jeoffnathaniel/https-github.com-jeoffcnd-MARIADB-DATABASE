import mysql.connector
from datetime import datetime
import tkinter as tk
from tkinter import messagebox, simpledialog, scrolledtext
from tkinter import ttk  


conn = mysql.connector.connect(
    host="localhost",
    user="trial",
    password="trialpw",
    database="trial"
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

        def startquery1(org_id):
            run_query1(content, org_id, cursor)
        
        def startquery2(content, org_id):
            query2(content, org_id)

        def startquery3(content, org_id):
            query3(content, org_id)


        entries = {}
        def startquery4(content, org_id, entries):
            acad_year = entries["Academic Year"].get()
            query4(content, org_id,acad_year)

        def startquery5(content, org_id):
            query5(content, org_id)

        def startquery6(content, org_id):
            for widget in content.winfo_children():
                widget.destroy()

            tk.Label(content, text="Select Academic Semester:").grid(row=0, column=0, sticky="w", pady=2)
            tk.Label(content, text="Select Academic Year:").grid(row=2, column=0, sticky="w", pady=10)

            
            try:
                cursor.execute("""
                    SELECT DISTINCT academic_sem 
                    FROM SERVES
                    WHERE org_id = %s
                    ORDER BY 
                        CASE academic_sem
                            WHEN '1st' THEN 1
                            WHEN '2nd' THEN 2
                            WHEN 'Midyear' THEN 3
                            ELSE 4
                        END
                """, (org_id,))
                semesters = [row[0] for row in cursor.fetchall()]

            except Exception as e:
                semesters = []
                messagebox.showerror("Error", f"Failed to fetch semesters:\n{e}")

            
            try:
                cursor.execute("""
                    SELECT DISTINCT academic_year 
                    FROM SERVES
                    WHERE org_id = %s
                    ORDER BY academic_year
                """, (org_id,))
                years = [row[0] for row in cursor.fetchall()]
            except Exception as e:
                years = []
                messagebox.showerror("Error", f"Failed to fetch academic years:\n{e}")

            selected_sem = [None] 
            selected_year = [None]

            def select_semester(sem): # pick here
                selected_sem[0] = sem
                # tiga update buttons ui to show selection
                for btn in sem_buttons:
                    btn.config(relief=tk.RAISED)
                for btn in sem_buttons:
                    if btn.cget("text") == sem:
                        btn.config(relief=tk.SUNKEN)

            def select_year(year):
                selected_year[0] = year
                # tiga update buttons ui to show selection
                for btn in year_buttons:
                    btn.config(relief=tk.RAISED)
                for btn in year_buttons:
                    if btn.cget("text") == year:
                        btn.config(relief=tk.SUNKEN)

            # sem buttons
            sem_buttons = []
            if semesters:
                for i, sem in enumerate(semesters):
                    btn = tk.Button(content, text=sem, width=10, command=lambda s=sem: select_semester(s))
                    btn.grid(row=1, column=i, padx=5, pady=2)
                    sem_buttons.append(btn)
            else:
                tk.Label(content, text="No semester available").grid(row=1, column=0, padx=5, pady=2)

            # year buttons
            year_buttons = []
            if years:
                for i, year in enumerate(years):
                    btn = tk.Button(content, text=year, width=12, command=lambda y=year: select_year(y))
                    btn.grid(row=3, column=i, padx=5, pady=2)
                    year_buttons.append(btn)
            else:
                tk.Label(content, text="No academic year available").grid(row=3, column=0, padx=5, pady=2)

            def on_submit():
                if not selected_sem[0] or not selected_year[0]: # need both
                    messagebox.showwarning("Input Error", "Please select both semester and academic year.")
                    return
                # call query 6 since meron na u inputted selected sem and year
                query6(content, org_id, selected_sem[0], selected_year[0])

            submit_btn = tk.Button(content, text="Show Late Payments", command=on_submit)
            submit_btn.grid(row=4, column=0, columnspan=max(len(semesters), len(years), 1), pady=10)


        def query6(content, org_id, acad_sem, acad_year):
            
            for widget in content.winfo_children():
                if isinstance(widget, tk.Label) and widget.cget("text").startswith("Late Payments"):
                    widget.destroy()

            try:
                sql = """
                SELECT M.student_num, M.fname, M.lname, F.description, F.amount, F.date_paid, F.payment_deadline
                FROM MEMBER M
                JOIN FEE F ON M.student_num = F.student_num
                WHERE F.org_id = %s
                AND EXISTS (
                    SELECT 1 FROM SERVES S 
                    WHERE S.student_num = M.student_num
                        AND S.org_id = F.org_id
                        AND S.academic_year = %s
                        AND S.academic_sem = %s
                )
                AND F.date_paid > F.payment_deadline
                ORDER BY F.date_paid;
                """
                cursor.execute(sql, (org_id, acad_year, acad_sem))
                results = cursor.fetchall()

                if not results:
                    tk.Label(content, text="No late payments found for selected semester and academic year.").grid(row=5, column=0, columnspan=3)
                    return

                # https://www.geeksforgeeks.org/enumerate-in-python/
                header = ["Student Number", "First Name", "Last Name", "Fee Description", "Amount", "Date Paid", "Payment Deadline"]
                for col, head in enumerate(header):
                    tk.Label(content, text=head, font=("Arial", 10, "bold")).grid(row=5, column=col, padx=5, pady=2)

                for row_num, row in enumerate(results, start=6):
                    for col_num, val in enumerate(row):
                        tk.Label(content, text=str(val)).grid(row=row_num, column=col_num, padx=5, pady=2)

            except Exception as e:
                messagebox.showerror("Failed to load late payments", str(e))


        def startquery7(content, org_id):
            query7(content, org_id)

        def startquery8(content,org_id):
            query8(content, org_id)

        def startquery9(content,org_id):
            query9(content, org_id)

        def startquery10(content,org_id):
            query10(content, org_id)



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


        # per queries
        add_sidebar_button("View all members by category", startquery1, org_id)
        add_sidebar_button("Members with unpaid fees for a semester/year", startquery2, content, org_id)
        add_sidebar_button("Members unpaid fees for all organization", startquery3,content, org_id)
        add_sidebar_button("wala laman Executive committee members by role/year", startquery4, content, org_id, entries)
        add_sidebar_button("Members by role", startquery5, content, org_id)
        add_sidebar_button("wala Late payments by members in semester/year", startquery6, content, org_id)
        add_sidebar_button("wala Active vs inactive member in last given semester", startquery7, content, org_id)
        add_sidebar_button("wala Organizations a member serves in with roles", startquery8, content, org_id)
        add_sidebar_button("Fee payment history for a member in organization", startquery9, content, org_id)
        add_sidebar_button("Members in the organization for a specific year/semester", startquery10, content, org_id)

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

    def run_query(query, params=()):
        try:
            cursor.execute(query, params)
            rows = cursor.fetchall()
            return rows  # Always return list (possibly empty)
        except Exception as e:
            # You could handle errors here or raise
            print(f"DB error: {e}")
            return []


    def display_result(text):
        """
        Opens a new window to display the query result text in a scrollable text box.
        """
        result_window = tk.Toplevel(root)
        result_window.title("query Result")
        text_area = scrolledtext.ScrolledText(result_window, width=100, height=30)
        text_area.pack(fill=tk.BOTH, expand=True)
        text_area.insert(tk.END, text)
        text_area.config(state='disabled')

    # def query1_select_org():
    #     try:
    #         cursor.execute("SELECT org_id FROM ORGANIZATION")
    #         org_ids = [row[0] for row in cursor.fetchall()]
    #     except Exception as e:
    #         messagebox.showerror("Error", f"Failed to load org IDs: {e}")
    #         return

    #     if not org_ids:
    #         messagebox.showinfo("Info", "No organizations found.")
    #         return

    #     indicator = tk.Toplevel(root)
    #     indicator.title("Select Organization")

    #     tk.Label(indicator, text="Select Organization ID:").pack(pady=10)

    #     for oid in org_ids:
    #         btn = tk.Button(indicator, text=str(oid), command=lambda oid=oid: run_query1(oid, indicator))
    #         btn.pack(pady=2)



    def run_query1(content_frame, org_id, cursor):
        
        for widget in content_frame.winfo_children():
            widget.destroy()

        query = """
        SELECT m.student_num, m.fname, m.lname, s.role, s.status, m.sex, m.course, s.academic_year, s.committee
        FROM MEMBER m JOIN SERVES s ON m.student_num = s.student_num
        WHERE s.org_id = %s
        ORDER BY s.role, s.status, m.sex, m.course, s.academic_year
        """
        try:
            cursor.execute(query, (org_id,))
            rows = cursor.fetchall()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to run query:\n{e}")
            return

        if not rows:
            messagebox.showinfo("query", "No data found.")
            return

        header = f"{'Stud No.'} | {'Name'} | {'Role'} | {'Status'} | {'Sex'} | {'Course'} | {'Year'} | {'Committee'}\n"
        separator = "-" * len(header) + "\n"
        display = header + separator

        for r in rows:
            name = f"{r[1]} {r[2]}"
            display += f"{r[0]} | {name} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]} | {r[8]}\n"

        
        text_widget = scrolledtext.ScrolledText(content_frame, width=100, height=30, wrap='none')
        text_widget.insert('1.0', display)
        text_widget.configure(state='disabled', font=('Courier New', 10))
        text_widget.pack(fill='both', expand=True)





    # def select_from_list(title, prompt, options, callback):
    #     """
    #     Popup window with buttons for each option.
    #     When user clicks a button, calls callback(selected_option).
    #     """
    #     win = tk.Toplevel(root)
    #     win.title(title)
    #     tk.Label(win, text=prompt).pack(pady=10)
        
    #     for opt in options:
    #         btn = tk.Button(win, text=str(opt), width=30,
    #                         command=lambda opt=opt: (callback(opt), win.destroy()))
    #         btn.pack(pady=2)
            
    # def get_org_ids(callback):
    #     try:
    #         cursor.execute("SELECT org_id FROM ORGANIZATION")
    #         org_ids = [row[0] for row in cursor.fetchall()]
    #     except Exception as e:
    #         messagebox.showerror("Error", f"Failed to load org IDs: {e}")
    #         return
    #     if not org_ids:
    #         messagebox.showinfo("Info", "No organizations found.")
    #         return
    #     select_from_list("Select Organization", "Choose Organization ID:", org_ids, callback)
        
    # def show_academic_years(content_frame, org_id, on_year_selected):
    #     """
    #     Displays academic years as buttons inside content_frame.
    #     When a year button is clicked, calls on_year_selected(year).
    #     """
        
    #     for widget in content_frame.winfo_children():
    #         widget.destroy()

    #     try:
    #         cursor.execute("SELECT DISTINCT academic_year FROM SERVES WHERE org_id = %s ORDER BY academic_year DESC", (org_id,))
    #         years = [row[0] for row in cursor.fetchall()]
    #     except Exception as e:
    #         messagebox.showerror("Error", f"Failed to load academic years:\n{e}")
    #         return

    #     if not years:
    #         messagebox.showinfo("Info", "No academic years found.")
    #         return

    #     for year in years:
    #         btn = tk.Button(content_frame, text=str(year), width=15,
    #                         command=lambda y=year: on_year_selected(y))
    #         btn.pack(pady=5)

    # def show_academic_semesters(content_frame, selected_year, on_semester_selected):
    #     """
    #     Displays academic semesters as buttons inside content_frame.
    #     When a semester button is clicked, calls on_semester_selected(semester).
    #     """
        
    #     for widget in content_frame.winfo_children():
    #         widget.destroy()

    #     semesters = ['1st', '2nd', 'Midyear']

    #     for sem in semesters:
    #         btn = tk.Button(content_frame, text=sem, width=15,
    #                         command=lambda s=sem: on_semester_selected(s))
    #         btn.pack(pady=5)

    def query2(content_frame, org_id):
        

        for widget in content_frame.winfo_children():
            widget.destroy()

        selected_year = None
        selected_sem = None

        results_frame = tk.Frame(content_frame)
        results_frame.pack(fill='both', expand=True, pady=10)

        def show_results(rows):
            for widget in results_frame.winfo_children():
                widget.destroy()

            if not rows:
                tk.Label(results_frame, text="No records found.").pack()
                return

            

            header = f"{'Student Num'} | {'First Name'} | {'Last Name'} | {'Role'} | {'Year'} | {'Semester'}\n"
            separator = "-" * len(header) + "\n"
            display = header + separator

            for r in rows:
                if not isinstance(r, (list, tuple)) or len(r) < 6:
                    print("Skipping invalid row:", r)
                    continue
                display += f"{r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]}\n"

            text_widget = tk.Text(results_frame, wrap='none', height=20, width=80)
            text_widget.insert('1.0', display)
            text_widget.configure(state='disabled', font=('Courier New', 10))
            text_widget.pack(fill='both', expand=True)

        def on_sem_selected(semester):
            nonlocal selected_sem
            selected_sem = semester

            query = """
                SELECT m.student_num, m.fname, m.lname, s.role, s.academic_year, s.academic_sem
                FROM SERVES s
                JOIN MEMBER m ON s.student_num = m.student_num
                LEFT JOIN FEE f ON m.student_num = f.student_num AND f.org_id = s.org_id AND f.date_paid IS NOT NULL
                WHERE s.org_id = %s AND s.academic_year = %s AND s.academic_sem = %s AND f.fee_id IS NULL
                ORDER BY m.lname, m.fname
            """
            rows = run_query(query, (org_id, selected_year, selected_sem))
            show_results(rows)

        def on_year_selected(year):
            nonlocal selected_year
            selected_year = year

            for widget in results_frame.winfo_children():
                widget.destroy()

            semester_frame = tk.Frame(results_frame)
            semester_frame.pack(pady=5)

            tk.Label(semester_frame, text="Select Semester:").pack(side='left')

            semesters = ['1st', '2nd', 'midyear']
            for sem in semesters:
                btn = tk.Button(semester_frame, text=sem, command=lambda s=sem: on_sem_selected(s))
                btn.pack(side='left', padx=5)

        
        for widget in results_frame.winfo_children():
            widget.destroy()

        tk.Label(results_frame, text="Select Academic Year:").pack(pady=5)

        query_years = """
            SELECT DISTINCT academic_year
            FROM SERVES
            WHERE org_id = %s
            ORDER BY academic_year DESC
        """
        academic_years = [row[0] for row in run_query(query_years, (org_id,))]

        if not academic_years:
            tk.Label(results_frame, text="No academic years found.").pack()
            return

        year_buttons_frame = tk.Frame(results_frame)
        year_buttons_frame.pack(pady=5)

        for year in academic_years:
            btn = tk.Button(year_buttons_frame, text=year, command=lambda y=year: on_year_selected(y))
            btn.pack(side='left', padx=5)



    # 3. View a member’s unpaid fees for all their orgs
    def query3(content_frame, org_id):
        
        
        for widget in content_frame.winfo_children():
            widget.destroy()

        try:
            cursor.execute("SELECT DISTINCT student_num FROM SERVES WHERE org_id = %s ORDER BY student_num", (org_id,))
            students = [row[0] for row in cursor.fetchall()]
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load students:\n{e}")
            return

        if not students:
            messagebox.showinfo("Info", "No members found.")
            return

        def display_result(rows):
            # Clear previous results
            for widget in content_frame.winfo_children():
                if isinstance(widget, tk.Text) or isinstance(widget, tk.Label) and widget.cget("text").startswith("Org ID"):
                    widget.destroy()

            if not rows:
                tk.Label(content_frame, text="No unpaid fees found.", fg="red").pack(pady=5)
                return

            header = f"{'Org ID'} | {'Academic Year'} | {'Semester'} | {'Amount'} | {'Deadline'}\n"
            separator = "-" * len(header) + "\n"
            display = header + separator

            for r in rows:
                org_id_val = str(r[0]) 
                year = r[1] 
                sem = r[2] 
                amount = f"{r[3]}" 
                # https://www.programiz.com/python-programming/datetime/strftime
                deadline = r[4].strftime("%Y-%m-%d") 
                display += f"{org_id_val} | {year} | {sem} | {amount} | {deadline}\n"

            text_widget = tk.Text(content_frame, wrap='none', height=10, width=70)
            text_widget.insert('1.0', display)
            text_widget.configure(state='disabled', font=('Courier New', 10))
            text_widget.pack(pady=10)

        def on_student_click(student_num):
            query = """
            SELECT f.org_id, s.academic_year, s.academic_sem, f.amount, f.payment_deadline
            FROM FEE f
            JOIN SERVES s ON f.student_num = s.student_num AND f.org_id = s.org_id
            WHERE f.student_num = %s AND f.date_paid IS NULL
            """
            rows = run_query(query, (student_num,))
            if not rows:
                messagebox.showinfo("Result", f"No unpaid fees for {student_num}.")
                return
            display_result(rows)

        tk.Label(content_frame, text="Select a student:", font=("Arial", 14)).pack(pady=10)

        for stud in students:
            btn = tk.Button(content_frame, text=stud, width=20, command=lambda s=stud: on_student_click(s))
            btn.pack(pady=2)



    # 4. View all executive committee members of a given org and academic year with specific roles
    def query4(content_frame, org_id, acad_year):
        for widget in content_frame.winfo_children():
            widget.destroy()

        results_frame = tk.Frame(content_frame)
        results_frame.pack(fill='both', expand=True, pady=10)

        # ito lang ung nilagay kong execs
        executive_roles = ['President', 'Vice President', 'Secretary']
        placeholders = '%s, %s, %s' 


        try:
            query = f"""
                SELECT m.student_num, m.fname, m.lname, s.role
                FROM MEMBER m
                JOIN SERVES s ON m.student_num = s.student_num
                WHERE s.org_id = %s AND s.academic_year = %s AND s.role IN ({placeholders})
                ORDER BY s.role
            """
            cursor.execute(query, [org_id, acad_year] + executive_roles)
            rows = cursor.fetchall()

        except Exception as e:
            messagebox.showerror("Error", f"Failed:\n{e}")
            return

        if not rows:
            tk.Label(results_frame, text="No executive committee members found.").pack()
            return

        
        header = f"{'Student Num'} | {'First Name'} | {'Last Name'} | {'Role'}\n"
        separator = "-" * len(header) + "\n"
        display = header + separator

        for r in rows:
            display += f"{r[0]} | {r[1]} | {r[2]} | {r[3]}\n"

        text_widget = tk.Text(results_frame, wrap='none', height=15, width=70)
        text_widget.insert('1.0', display)
        text_widget.configure(state='disabled', font=('Courier New', 10))
        text_widget.pack(fill='both', expand=True)


    # 5. View all members with a given role (e.g. President) for all academic years in reverse chronological order
    def query5(content_frame, org_id):
        
        for widget in content_frame.winfo_children():
            widget.destroy()

        
        btn_frame = tk.Frame(content_frame)
        btn_frame.pack(pady=5)

        
        results_frame = tk.Frame(content_frame)
        results_frame.pack(fill='both', expand=True, pady=10)

        
        
        try:
            cursor.execute("SELECT DISTINCT role FROM SERVES WHERE org_id = %s ORDER BY role", (org_id,))
            roles = [row[0] for row in cursor.fetchall()]
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load roles:\n{e}")
            return

        if not roles:
            messagebox.showinfo("Info", "No roles found for this organization.")
            return

        def display_result(rows):
            
            for widget in results_frame.winfo_children():
                widget.destroy()

            if not rows:
                tk.Label(results_frame, text="No records found.", fg="red").pack()
                return

            header = f"{'Student Num'} | {'First Name'} | {'Last Name'} | {'Academic Year'}\n"
            separator = "-" * len(header) + "\n"
            display = header + separator

            for r in rows:
                display += f"{r[0]} | {r[1]} | {r[2]} | {r[3]}\n"

            text_widget = tk.Text(results_frame, wrap='none', height=15, width=70)
            text_widget.insert('1.0', display)
            text_widget.configure(state='disabled', font=('Courier New', 10))
            text_widget.pack(fill='both', expand=True)

        def select_role(role):
            query = """
            SELECT m.student_num, m.fname, m.lname, s.academic_year
            FROM MEMBER m JOIN SERVES s ON m.student_num = s.student_num
            WHERE s.org_id = %s
            AND s.role = %s
            ORDER BY s.academic_year DESC
            """
            
            cursor.execute(query, (org_id, role))
            rows = cursor.fetchall()
            display_result(rows)

        
        for r in roles:
            btn = tk.Button(btn_frame, text=r, width=20, command=lambda role=r: select_role(role))
            btn.pack(pady=3)


    # 6. View all late payments made by members of a given org for a semester & academic year
    
    def query6(content_frame, org_id, acad_sem, acad_year):
        # Clear previous widgets
        for widget in content_frame.winfo_children():
            widget.destroy()

        result_frame = tk.Frame(content_frame)
        result_frame.pack(fill='both', expand=True, pady=10)

        def display_result(text):
            for w in result_frame.winfo_children():
                w.destroy()
            text_widget = tk.Text(result_frame, wrap='none', height=20, width=90)
            text_widget.insert('1.0', text)
            text_widget.configure(state='disabled', font=('Courier New', 10))
            text_widget.pack(fill='both', expand=True)

        try:
            query = """
                SELECT m.student_num, m.fname, m.lname, f.fee_id, f.description, f.amount, f.date_paid, f.payment_deadline
                FROM MEMBER m
                NATURAL JOIN FEE f
                NATURAL JOIN ORGANIZATION o
                WHERE o.organization_id = %s
                AND f.academic_sem = %s
                AND f.academic_year = %s
                AND f.date_paid > f.payment_deadline
                ORDER BY m.lname, m.fname, f.date_paid
            """
            cursor.execute(query, (org_id, acad_sem, acad_year))
            rows = cursor.fetchall()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load late payments:\n{e}")
            return

        if not rows:
            display_result("No late payments found for this organization in the specified semester and academic year.")
            return

        header = "Student Num | First Name | Last Name | Fee ID | Description | Amount | Date Paid | Payment Deadline\n"
        separator = "-" * len(header) + "\n"
        display_text = header + separator

        for row in rows:
            # Format each column as string, handle None safely
            line = " | ".join(str(x) if x is not None else "" for x in row)
            display_text += line + "\n"

        display_result(display_text)



        # https://stackoverflow.com/questions/16996432/how-do-i-bind-the-enter-key-to-a-function-in-tkinter

    # 7. View percentage of active vs inactive members of an org for last n semesters
    def query7(content_frame, org_id):
        for widget in content_frame.winfo_children():
            widget.destroy()

        tk.Label(content_frame, text="Enter number of semesters to include:", font=("Arial", 12)).pack(pady=5)

        entry_n = tk.Entry(content_frame, width=10)
        entry_n.pack(pady=5)

        result_frame = tk.Frame(content_frame)
        result_frame.pack(fill='both', expand=True, pady=10)

        def display_result(text):
            
            for widget in result_frame.winfo_children():
                widget.destroy()

            text_widget = tk.Text(result_frame, wrap='none', height=20, width=80)
            text_widget.insert('1.0', text)
            text_widget.configure(state='disabled', font=('Courier New', 10))
            text_widget.pack(fill='both', expand=True)

        def on_enter(event=None):
            n_str = entry_n.get()
            if not n_str.isdigit():
                display_result("Please enter a valid integer number of semesters.")
                return

            n = int(n_str)

            count_query = f"""
            WITH recent_semesters AS (
                SELECT DISTINCT academic_year, academic_sem
                FROM SERVES
                WHERE org_id = %s
                ORDER BY academic_year DESC, academic_sem DESC
                LIMIT {n}
            )
            SELECT s.status, COUNT(DISTINCT s.student_num) AS member_count
            FROM SERVES s
            JOIN recent_semesters rs ON s.academic_year = rs.academic_year AND s.academic_sem = rs.academic_sem
            WHERE s.org_id = %s
            GROUP BY s.status
            """

            active_query = f"""
            WITH recent_semesters AS (
                SELECT DISTINCT academic_year, academic_sem
                FROM SERVES
                WHERE org_id = %s
                ORDER BY academic_year DESC, academic_sem DESC
                LIMIT {n}
            )
            SELECT DISTINCT s.student_num
            FROM SERVES s
            JOIN recent_semesters rs ON s.academic_year = rs.academic_year AND s.academic_sem = rs.academic_sem
            WHERE s.org_id = %s AND s.status = 'active'
            ORDER BY s.student_num
            """

            try:
                # get the values found to be compared later
                counts = run_query(count_query, (org_id, org_id))
                active_members = run_query(active_query, (org_id, org_id))

                # here ung mga available members (active)
                display_text = counts + "\n\nActive Members:\n"

                #handler if wala
                if "No results found." in active_members or "Error:" in active_members:
                    display_text += "None"
                else:
                    lines = active_members.strip().split('\n') #if meron
                    

                    for line in lines[2:]:
                        if line.strip():
                            student_num = line.split('\t')[0]
                            display_text += f"- {student_num}\n"

                display_result(display_text)

            except Exception as e:
                display_result(f"An error occurred:\n{e}")

        
        entry_n.bind('<Return>', on_enter)




    # 8. View all organizations a member serves in with their roles
    def query8(content_frame):
        #error
        
        for widget in content_frame.winfo_children():
            widget.destroy()

        try:
            cursor.execute("""
                SELECT DISTINCT m.student_num, m.fname, m.lname 
                FROM MEMBER m
                JOIN SERVES s ON m.student_num = s.student_num
                ORDER BY m.lname, m.fname
            """)
            students = cursor.fetchall()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load students:\n{e}")
            return

        if not students:
            messagebox.showinfo("Info", "No students found.")
            return

        tk.Label(content_frame, text="Select a student:", font=("Arial", 14)).pack(pady=5)

        def on_student_selected(studno):
            query = """
            SELECT o.org_name, s.role, s.status, s.academic_year, s.academic_sem
            FROM ORGANIZATION o
            JOIN SERVES s ON o.org_id = s.org_id
            WHERE s.student_num = %s
            ORDER BY s.academic_year DESC, s.academic_sem DESC
            """
            result = run_query(query, (studno,))
            display_result(result)

        for studno, fname, lname in students:
            btn_text = f"{lname}, {fname} ({studno})"
            btn = tk.Button(content_frame, text=btn_text, width=40, anchor="w",
                            command=lambda sn=studno: on_student_selected(sn))
            btn.pack(pady=2)


    def query9(content_frame, org_id):
        
        for widget in content_frame.winfo_children():
            widget.destroy()

        
        students_frame = tk.Frame(content_frame)
        students_frame.pack(fill='x', pady=5)

        
        result_frame = tk.Frame(content_frame)
        result_frame.pack(fill='both', expand=True, pady=10)

        def display_result(text):
            for w in result_frame.winfo_children():
                w.destroy()
            text_widget = tk.Text(result_frame, wrap='none', height=20, width=80)
            text_widget.insert('1.0', text)
            text_widget.configure(state='disabled', font=('Courier New', 10))
            text_widget.pack(fill='both', expand=True)

        # get the students
        try:
            cursor.execute("""
                SELECT DISTINCT m.student_num, m.fname, m.lname
                FROM MEMBER m
                JOIN SERVES s ON m.student_num = s.student_num
                WHERE s.org_id = %s
                ORDER BY m.lname, m.fname
            """, (org_id,))
            students = cursor.fetchall()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load students:\n{e}")
            return

        if not students:
            messagebox.showinfo("Info", "No students found.")
            return

        tk.Label(students_frame, text="Select a student to view fees:", font=("Arial", 14)).pack(anchor='w', pady=5)

        def on_student_selected(studno):
            # get here then to be used to show data for the fee (student num and org id)
            query = """
                SELECT fee_id, description, amount, date_paid, payment_deadline
                FROM FEE
                WHERE student_num = %s AND org_id = %s
                ORDER BY payment_deadline DESC
            """
            try:
                cursor.execute(query, (studno, org_id))
                fees = cursor.fetchall()
                if not fees:
                    display_result("No fees found for this student.") # once clicked, it will be put here ung details for fee niya
                    return

                lines = ["Fee ID | Description | Amount | Date Paid | Payment Deadline"]
                for fee in fees:
                    line = " | ".join(str(x) if x is not None else "" for x in fee)
                    lines.append(line)
                display_result("\n".join(lines))
            except Exception as e:
                display_result(f"Error loading fees:\n{e}")

        
        
        for studno, fname, lname in students:
            btn_text = f"{lname}, {fname} ({studno})"
            btn = tk.Button(students_frame, text=btn_text, width=40, anchor="w",
                            command=lambda sn=studno: on_student_selected(sn))
            btn.pack(pady=2)



    def query10(content_frame, org_id):
        
        for widget in content_frame.winfo_children():
            widget.destroy()

        
        controls_frame = tk.Frame(content_frame)
        controls_frame.pack(fill='x', pady=5)

        
        result_frame = tk.Frame(content_frame)
        result_frame.pack(fill='both', expand=True, pady=10)

        def display_result(text):
            for w in result_frame.winfo_children():
                w.destroy()
            text_widget = tk.Text(result_frame, wrap='none', height=20, width=80)
            text_widget.insert('1.0', text)
            text_widget.configure(state='disabled', font=('Courier New', 10))
            text_widget.pack(fill='both', expand=True)

        # base of acad year
        try:
            cursor.execute("""
                SELECT DISTINCT academic_year
                FROM SERVES
                WHERE org_id = %s
                ORDER BY academic_year DESC
            """, (org_id,)) # get all org id
            years = [row[0] for row in cursor.fetchall()]
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load academic years:\n{e}")
            return

        if not years:
            messagebox.showinfo("Info", "No academic years found.")
            return

        # years selection (available)
        year_label = tk.Label(controls_frame, text="Select academic year:", font=("Arial", 14))
        year_label.pack(anchor='w')

        year_buttons_frame = tk.Frame(controls_frame)
        year_buttons_frame.pack(anchor='w', pady=2)

        semester_label = tk.Label(controls_frame, text="", font=("Arial", 14))
        semester_label.pack(anchor='w')

        semester_buttons_frame = tk.Frame(controls_frame)
        semester_buttons_frame.pack(anchor='w')

        def on_year_selected(acad_year):
            # para malipat-lipat mo
            for w in semester_buttons_frame.winfo_children():
                w.destroy()
            for w in result_frame.winfo_children():
                w.destroy()

            semester_label.config(text=f"Year: {acad_year} — Select semester:")

            semesters = ['1st', '2nd', 'Midyear']
            for sem in semesters:
                btn = tk.Button(semester_buttons_frame, text=sem, width=10,
                                command=lambda s=sem: on_sem_selected(acad_year, s))
                btn.pack(side='left', padx=3)

        def on_sem_selected(acad_year, acad_sem):
            # for sem chceker
            query = """
                SELECT m.student_num, m.fname, m.lname, s.role, s.status
                FROM MEMBER m JOIN SERVES s ON m.student_num = s.student_num
                WHERE s.org_id = %s
                AND s.academic_year = %s
                AND s.academic_sem = %s
                ORDER BY m.lname, m.fname
            """
            try:
                cursor.execute(query, (org_id, acad_year, acad_sem))
                members = cursor.fetchall()

                if not members:
                    display_result("No members found for this year and semester.")
                    return

                lines = ["Student Num | First Name | Last Name | Role | Status"]
                for row in members:
                    lines.append(" | ".join(str(x) if x is not None else "" for x in row))
                display_result("\n".join(lines))
            except Exception as e:
                display_result(f"Error loading members:\n{e}")

        # year buttons
        for year in years:
            btn = tk.Button(year_buttons_frame, text=year, width=10,
                            command=lambda y=year: on_year_selected(y))
            btn.pack(side='left', padx=3)



    #=================TO DO=====================
    #create function for exec members for viewing only
    #all the querys generated (as asked in the specs) should have a button
   
        


    root.mainloop()


if __name__ == "__main__":
    UI()
