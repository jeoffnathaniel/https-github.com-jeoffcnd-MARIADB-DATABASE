import mysql.connector
from datetime import datetime
import tkinter as tk
from tkinter import messagebox, simpledialog, scrolledtext
from tkinter import ttk  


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
    root.geometry("1420x720")
    root.configure(bg="#FAFCFF")
    buttonbackground = "#D7F1FF"
    buttonfont = "black"
    buttonclickedactive = "#FFC8E7"


    def show_login_register(buttonbackground, buttonfont, buttonclickedactive):
            for widget in root.winfo_children():
                widget.destroy()

            root.configure(bg="#FAFCFF")

            tk.Label(root, text="Welcome to Membership System", bg="#FAFCFF",fg="black", font=("Arial", 18, "bold")).pack(pady=50)  # pink text

            tk.Label(root, text="Username", bg="#FAFCFF", fg="#333333", font=("Arial", 12)).pack()
            entry_user = tk.Entry(root, bg="#E3F2FD", fg="black", highlightthickness=1, highlightbackground="#A8D0FF", relief="flat")
            entry_user.pack(pady=(0, 10), ipadx=5, ipady=3)

            tk.Label(root, text="Password", bg="#FAFCFF", fg="#333333", font=("Arial", 12)).pack()
            entry_pass = tk.Entry(root, show='*', bg="#E3F2FD", fg="black", highlightthickness=1, highlightbackground="#A8D0FF", relief="flat")
            entry_pass.pack(pady=(0, 20), ipadx=5, ipady=3)

            def login():
                username = entry_user.get()
                password = entry_pass.get()

                cursor.execute("SELECT org_id FROM organization WHERE org_username=%s AND org_password=%s", (username, password))
                org_result = cursor.fetchone()

                if org_result:
                    org_id = org_result[0]
                    launch_org_dashboard(org_id)
                    return

                cursor.execute("SELECT student_num FROM member WHERE member_username=%s AND member_password=%s", (username, password))
                member_result = cursor.fetchone()

                if member_result:
                    student_num = member_result[0]
                    launch_member_dashboard(student_num)
                    return

                messagebox.showerror("Login Failed", "Invalid credentials.")

            def AddOrg():
                for widget in root.winfo_children():
                    widget.destroy()

                root.title("Add Organization")
                root.geometry("1420x720")
                root.configure(bg="#FAFCFF")

                tk.Label(root, text="Organization ID", font=("Arial", 12), bg="#FAFCFF", fg="black").pack(pady=5)
                entry_org_id = tk.Entry(root, bg="#E3F2FD", highlightthickness=1, highlightbackground="#A8D0FF", relief="flat")
                entry_org_id.pack()

                tk.Label(root, text="Organization Username", font=("Arial", 12), bg="#FAFCFF", fg="black").pack(pady=5)
                entry_username = tk.Entry(root, bg="#E3F2FD", highlightthickness=1, highlightbackground="#A8D0FF", relief="flat")
                entry_username.pack()

                tk.Label(root, text="Password", font=("Arial", 12), bg="#FAFCFF", fg="black").pack(pady=5)
                entry_password = tk.Entry(root, show="*", bg="#E3F2FD", highlightthickness=1, highlightbackground="#A8D0FF", relief="flat")
                entry_password.pack()

                tk.Label(root, text="Organization Name", font=("Arial", 12), bg="#FAFCFF",fg="black").pack(pady=5)
                entry_org_name = tk.Entry(root, bg="#E3F2FD", highlightthickness=1, highlightbackground="#A8D0FF", relief="flat")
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
                        show_login_register(buttonbackground, buttonfont, buttonclickedactive)
                    except mysql.connector.IntegrityError:
                        messagebox.showerror("Error", "Organization ID or Username already exists.")
                        conn.rollback()
                    except mysql.connector.Error as e:
                        messagebox.showerror("Database Error", f"Failed to add organization: {e}")
                        conn.rollback()

                tk.Button(root, text="Submit", font=("Arial", 12), command=submit,
                        bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive).pack(pady=20)

                tk.Button(root, text="Back", font=("Arial", 12), 
                    command=lambda: show_login_register(buttonbackground, buttonfont, buttonclickedactive),
                    bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive).pack()


            def AddMember():
                for widget in root.winfo_children():
                    widget.destroy()

                root.title("Add Member")
                root.geometry("1420x720")
                root.configure(bg="#FAFCFF")

                entries = {}
                row = 0

                def create_label_entry(label_text, is_password=False):
                    nonlocal row
                    tk.Label(root, text=label_text, font=("Arial", 12), bg="#FAFCFF", fg="black").grid(row=row, column=0, sticky="e", pady=2)
                    entry = tk.Entry(root, show="*" if is_password else "", bg="#E3F2FD", highlightthickness=1, highlightbackground="#A8D0FF", relief="flat")
                    entry.grid(row=row, column=1, pady=2, padx=5)
                    entries[label_text] = entry
                    row += 1

                create_label_entry("Student Number")
                create_label_entry("Username")
                create_label_entry("Password", is_password=True)
                create_label_entry("First Name")
                create_label_entry("Middle Name (optional)")
                create_label_entry("Last Name")
                create_label_entry("Course")
                create_label_entry("Sex (M/F)")

                def submit_member():
                    data = {key: entry.get().strip() for key, entry in entries.items()}
                    required_fields = ["Student Number", "Username", "Password", "First Name", "Last Name", "Course", "Sex (M/F)"]
                    for field in required_fields:
                        if data[field] == "":
                            messagebox.showwarning("Missing Input", f"{field} is required.")
                            return

                    sex = data["Sex (M/F)"].upper()
                    if sex not in ["M", "F"]:
                        messagebox.showwarning("Invalid Input", "Sex must be 'M' or 'F'.")
                        return

                    try:
                        sql = """INSERT INTO MEMBER 
                            (student_num, member_username, member_password, fname, mname, lname, course, sex) 
                            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"""
                        cursor.execute(sql, (
                            data["Student Number"], data["Username"], data["Password"], data["First Name"],
                            data["Middle Name (optional)"], data["Last Name"], data["Course"], sex))
                        conn.commit()
                        messagebox.showinfo("Success", "Member added successfully!")
                        for entry in entries.values():
                            entry.delete(0, tk.END)
                    except mysql.connector.Error as e:
                        messagebox.showerror("Database Error", "Failed to add member: " + str(e))
                        conn.rollback()

                tk.Button(root, text="Submit", font=("Arial", 12), command=submit_member,
                        bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive).grid(row=row, column=0, columnspan=2, pady=10)
                row += 1

                tk.Button(root, text="Back", font=("Arial", 12), 
                        command=lambda: show_login_register(buttonbackground, buttonfont, buttonclickedactive),
                        bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive).grid(row=row, column=0, columnspan=2, pady=5)


            tk.Button(root, text="Login", font=("Arial", 12), command=login,
                    bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive).pack(pady=10)
            tk.Button(root, text="Register as Organization", font=("Arial", 12), command=AddOrg,
                    bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive).pack(pady=5)
            tk.Button(root, text="Register as Member", font=("Arial", 12), command=AddMember,
                    bg=buttonbackground, fg=buttonfont, activebackground=buttonclickedactive).pack(pady=5)


    def show_login_screen(root):
        root.configure(bg="#FAFCFF")
        buttonbackground = "#CAE3FF"  
        buttonfont = "black"
        buttonclickedactive = "#FFD6E8" 


        for widget in root.winfo_children():
            widget.destroy()
        show_login_register(buttonbackground, buttonfont, buttonclickedactive)

        
    #ORG VIEW
    def launch_org_dashboard(org_id):
        for widget in root.winfo_children():
            widget.destroy()
        root.configure(bg="#FAFCFF")

        #sidebar and content layout
        sidebar = tk.Frame(root, bg="#FFFFFF", width=200)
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

        def view_all_fees(content, org_id):
            ViewAllFee(content, org_id)

        def add_fee(content, org_id):
            AddFee(content, org_id)

        def delete_fee(content, org_id):
            DeleteFee(content, org_id)

        def update_fee(content, org_id):
            UpdateFee(content, org_id)

        def add_membership(content, org_id):
            AddMembership(content, org_id)

        def delete_membership(content, org_id):
            DeleteMembership(content, org_id)

        def update_membership(content, org_id):
            UpdateMembership(content, org_id)

        def startquery1(content, org_id, cursor):
            run_query1(content, org_id, cursor)
        
        def startquery2(content, org_id):
            query2(content, org_id)

        def startquery4(content, org_id):
            for widget in content.winfo_children():
                widget.destroy()

            selection_frame = tk.Frame(content, bg="#D6F0FF")
            selection_frame.pack(pady=10)

            tk.Label(selection_frame, text="Select Academic Year:", bg='#D6F0FF', font=('Arial', 11, 'bold')).pack(pady=5)

            try:
                cursor.execute("""
                    SELECT DISTINCT academic_year
                    FROM SERVES
                    WHERE org_id = %s
                    ORDER BY academic_year DESC
                """, (org_id,))
                years = cursor.fetchall()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load academic years:\n{e}")
                return

            if not years:
                tk.Label(selection_frame, text="No academic years found.").pack()
                return

            #create a button for each academic year
            for year_tuple in years:
                year = year_tuple[0]
                tk.Button(selection_frame, text=year, width=20, bg="#FFD6E8",
                        command=lambda y=year: query4(content, org_id, y)).pack(pady=2)

        def startquery5(content, org_id):
            query5(content, org_id)

        def startquery6(content, org_id):
            #clear content and set background color
            for widget in content.winfo_children():
                widget.destroy()
            content.configure(bg='#D6F0FF')

            #labels for selection instructions
            label_sem = tk.Label(content, text="Select Academic Semester:", font=('Segoe UI', 10), bg='#D6F0FF', fg='#000000')
            label_sem.grid(row=0, column=0, sticky="w", pady=2)

            label_year = tk.Label(content, text="Select Academic Year:", font=('Segoe UI', 10), bg='#D6F0FF', fg='#000000')
            label_year.grid(row=2, column=0, sticky="w", pady=10)

            #fetch semesters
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

            #fetch years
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

            def select_semester(sem):
                selected_sem[0] = sem
                for btn in sem_buttons:
                    btn.config(relief=tk.RAISED, bg="#FFD6E8", fg="#000000")
                for btn in sem_buttons:
                    if btn.cget("text") == sem:
                        btn.config(relief=tk.SUNKEN, bg="#9CCFE6", fg="#000000")  # Slightly darker blue for selected

            def select_year(year):
                selected_year[0] = year
                for btn in year_buttons:
                    btn.config(relief=tk.RAISED, bg="#FFD6E8", fg="#000000")
                for btn in year_buttons:
                    if btn.cget("text") == year:
                        btn.config(relief=tk.SUNKEN, bg="#9CCFE6", fg="#000000")

            # Create frames to center buttons
            sem_buttons_frame = tk.Frame(content, bg='#D6F0FF')
            sem_buttons_frame.grid(row=1, column=0, sticky="ew", pady=2)
            sem_buttons_frame.grid_columnconfigure(0, weight=1)

            year_buttons_frame = tk.Frame(content, bg='#D6F0FF')
            year_buttons_frame.grid(row=3, column=0, sticky="ew", pady=2)
            year_buttons_frame.grid_columnconfigure(0, weight=1)

            sem_buttons = []
            if semesters:
                for sem in semesters:
                    btn = tk.Button(sem_buttons_frame, text=sem, width=10,
                                    bg="#FFD6E8", fg="#000000",
                                    font=('Segoe UI', 10),
                                    command=lambda s=sem: select_semester(s))
                    btn.pack(side='left', padx=5, pady=2)
                    sem_buttons.append(btn)
            else:
                tk.Label(sem_buttons_frame, text="No semester available", font=('Segoe UI', 10), bg='#D6F0FF', fg='#000000').pack(pady=2)

            #year buttons
            year_buttons = []
            if years:
                for year in years:
                    btn = tk.Button(year_buttons_frame, text=year, width=12,
                                    bg="#FFD6E8", fg="#000000",
                                    font=('Segoe UI', 10),
                                    command=lambda y=year: select_year(y))
                    btn.pack(side='left', padx=5, pady=2)
                    year_buttons.append(btn)
            else:
                tk.Label(year_buttons_frame, text="No academic year available", font=('Segoe UI', 10), bg='#D6F0FF', fg='#000000').pack(pady=2)

            def on_submit():
                if not selected_sem[0] or not selected_year[0]:
                    messagebox.showwarning("Input Error", "Please select both semester and academic year.")
                    return
                query6(content, org_id, selected_sem[0], selected_year[0])

            submit_btn = tk.Button(content, text="Show Late Payments",
                                width=20,
                                bg="#FFD6E8", fg="#000000",
                                font=('Segoe UI', 10, 'bold'),
                                command=on_submit)
            submit_btn.grid(row=4, column=0, pady=10)

        def query6(content, org_id, acad_sem, acad_year):
            #clear previous widgets from row 5 and below
            for widget in content.winfo_children():
                info = widget.grid_info()
                if info and int(info["row"]) >= 5:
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
                    tk.Label(content, text="No late payments found for selected semester and academic year.",
                            font=("Segoe UI", 10), fg="#000000", bg="#D6F0FF").grid(row=5, column=0, columnspan=7, pady=10)
                    return

                header = ["Student Number", "First Name", "Last Name", "Fee Description", "Amount", "Date Paid", "Payment Deadline"]

                # Set content background baby blue
                content.configure(bg='#D6F0FF')

                # Header row with baby blue background and black bold text
                for col, head in enumerate(header):
                    lbl = tk.Label(content, text=head, font=("Segoe UI", 10, "bold"),
                                bg="#D6F0FF", fg="#000000", borderwidth=1, relief="raised")
                    lbl.grid(row=5, column=col, sticky="nsew", padx=1, pady=1)

                # Configure columns to expand evenly
                for col in range(len(header)):
                    content.grid_columnconfigure(col, weight=1)

                # Alternate row colors: baby pink and white
                colors = ("#FFD6E8", "#FFFFFF")

                for row_num, row in enumerate(results, start=6):
                    bg_color = colors[(row_num - 6) % 2]
                    for col_num, val in enumerate(row):
                        val_str = str(val) if val is not None else ""
                        lbl = tk.Label(content, text=val_str, font=("Segoe UI", 10),
                                    bg=bg_color, fg="#000000", anchor='w', borderwidth=1, relief="solid", padx=5, pady=2)
                        lbl.grid(row=row_num, column=col_num, sticky="nsew", padx=1, pady=1)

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
        # add_sidebar_button("View All Members", view_all_members, content, org_id)
        add_sidebar_button("View All Fees", view_all_fees, content, org_id)
        # add_sidebar_button("Add Fee", add_fee, content, org_id)
        # add_sidebar_button("Delete Fee", delete_fee, content, org_id)
        # add_sidebar_button("Update Fee", update_fee, content, org_id)
        # add_sidebar_button("View All Memberships", view_all_memberships, content, org_id)
        # add_sidebar_button("Add Membership Record", add_membership, content, org_id)
        # add_sidebar_button("Delete Membership Record", delete_membership, content, org_id)
        # add_sidebar_button("Update Membership Record", update_membership, content, org_id)


        # per queries
        add_sidebar_button("View All Members", startquery1, content, org_id, cursor)
        add_sidebar_button("View Members With Debt", startquery2, content, org_id)
        add_sidebar_button("View Executive Committee Members", startquery4, content, org_id)
        add_sidebar_button("View Members By Role", startquery5, content, org_id)
        add_sidebar_button("View Late Payments", startquery6, content, org_id)
        add_sidebar_button("View Active vs. Inactive", startquery7, content, org_id)
        add_sidebar_button("View Alumni Members", startquery8, content, org_id)
        add_sidebar_button("View Total Unpaid and Paid Fees", startquery9, content, org_id)
        add_sidebar_button("View Highest Debt", startquery10, content, org_id)

        def logout():
            for widget in root.winfo_children():
                widget.destroy()
            show_login_screen(root)

        tk.Button(sidebar, text="Logout", font=("Arial", 11), bg="#FFCCCC", fg="black",
                activebackground="#FF9999", relief="flat",
                command=logout).pack(side="bottom", fill="x", padx=10, pady=10)


        #welcome view
        def welcome_view(content, org_id):
            try:
                cursor.execute("SELECT org_name FROM ORGANIZATION WHERE org_id = %s", (org_id,))
                result = cursor.fetchone()
                if result:
                    org_name = result[0]
                else:
                    org_name = "Org"
            except Exception as e:
                org_name = "Org"

            for widget in content.winfo_children():
                widget.destroy()

            tk.Label(content, text=f"Welcome, {org_name}!", font=("Arial", 20, "bold"), bg="#FAFCFF").pack(pady=40)
            tk.Label(content, text="Use the sidebar to navigate.", font=("Arial", 12), bg="#FAFCFF").pack(pady=10)

        #default welcome screen
        load_content(welcome_view, content, org_id)


    #MEMBER VIEW
    def launch_member_dashboard(student_num):
        for widget in root.winfo_children():
            widget.destroy()
        root.configure(bg="#FAFCFF")

        # sidebar and content layout
        sidebar = tk.Frame(root, bg="#FFFFFF", width=200)
        sidebar.pack(side="left", fill="y")

        content = tk.Frame(root, bg="#FAFCFF")
        content.pack(side="right", fill="both", expand=True)

        def update_member(content, student_num):
            UpdateMember(content, student_num)

        def startquery3(content, student_num):
            query3(content, student_num)

        #clear and load content into right panel
        def load_content(view_func, *args):
            for widget in content.winfo_children():
                widget.destroy()
            tk.Label(content, text=f"Member Dashboard - {student_num}", bg="#FAFCFF", font=("Arial", 16)).pack(pady=20)
            view_func(*args)

        def add_sidebar_button(text, func, *args):
            tk.Button(sidebar, text=text, font=("Arial", 11), bg=buttonbackground, fg=buttonfont,
                    activebackground=buttonclickedactive, relief="flat", anchor="w",
                    command=lambda: load_content(func, *args)).pack(fill="x", padx=10, pady=2)

        add_sidebar_button("Update Member", update_member, content, student_num)
        add_sidebar_button("Members unpaid fees for all organization", startquery3, content, student_num)

        def logout():
            for widget in root.winfo_children():
                widget.destroy()
            show_login_screen(root)

        tk.Button(sidebar, text="Logout", font=("Arial", 11), bg="#FFCCCC", fg="black",
                activebackground="#FF9999", relief="flat",
                command=logout).pack(side="bottom", fill="x", padx=10, pady=10)
        
        #welcome view
        def welcome_view(content, student_num):
            try:
                cursor.execute("SELECT fname FROM MEMBER WHERE student_num = %s", (student_num,))
                result = cursor.fetchone()
                if result:
                    first_name = result[0]
                else:
                    first_name = "Member"
            except Exception as e:
                first_name = "Member"

            for widget in content.winfo_children():
                widget.destroy()

            tk.Label(content, text=f"Welcome, {first_name}!", font=("Arial", 20, "bold"), bg="#FAFCFF").pack(pady=40)
            tk.Label(content, text="Use the sidebar to navigate.", font=("Arial", 12), bg="#FAFCFF").pack(pady=10)

        #default welcome screen
        load_content(welcome_view, content, student_num)

    # show login/register at start
    show_login_register(buttonbackground, buttonfont, buttonclickedactive)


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

        header = f"{'Student Number':<15} | {'Username':<25} | {'Name':<25} | {'Course':<30} | {'Sex':<5}\n"
        separator = "-" * len(header) + "\n"
        display = header + separator

        for r in rows:
            full_name = f"{r[2]} {r[3] or ''} {r[4]}".strip()
            display += f"{str(r[0]):<15} | {str(r[1]):<25} | {full_name:<25} | {str(r[5]):<30} | {str(r[6]):<5}\n"

        text_widget = tk.Text(content_frame, wrap='none', height=20, width=95)
        text_widget.insert('1.0', display)
        text_widget.configure(state='disabled', font=('Courier New', 10))
        text_widget.pack(fill='both', expand=True)

    def ViewAllFee(content_frame, org_id):
        for widget in content_frame.winfo_children():
            widget.destroy()

        
            
           

        def delete_fee(fee_id):
            if not messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete Fee ID {fee_id}?"):
                return
            try:
                cursor.execute("DELETE FROM FEE WHERE fee_id = %s", (fee_id,))
                conn.commit()
                messagebox.showinfo("Deleted", f"Fee ID {fee_id} deleted successfully.")
                refresh_table(search_var.get())  
            except Exception as e:
                conn.rollback()
                messagebox.showerror("Error", f"Could not delete fee:\n{e}")

        def edit_fee(fee_id):
            try:
                cursor.execute("SELECT description, amount, date_paid, payment_deadline, student_num FROM FEE WHERE fee_id = %s", (fee_id,))
                fee = cursor.fetchone()
                if not fee:
                    messagebox.showerror("Error", "Selected fee record not found.")
                    return
            except Exception as e:
                messagebox.showerror("Error", f"Failed to fetch fee data:\n{e}")
                return

            edit_win = tk.Toplevel(content_frame)
            edit_win.title(f"Edit Fee ID {fee_id}")
            edit_win.geometry("350x300")
            edit_win.configure(bg="#D6F0FF")

            labels = ['Description', 'Amount', 'Date Paid (YYYY-MM-DD)', 'Deadline (YYYY-MM-DD)', 'Student Number']
            entries = []

            for i, label in enumerate(labels):
                tk.Label(edit_win, text=label, bg="#D6F0FF", font=("Segoe UI", 10)).grid(row=i, column=0, padx=10, pady=8, sticky='w')
                entry = tk.Entry(edit_win, font=("Segoe UI", 10))
                entry.grid(row=i, column=1, padx=10, pady=8)
                entry.insert(0, str(fee[i]) if fee[i] is not None else "")
                entries.append(entry)

            def save_changes():
                new_desc = entries[0].get().strip()
                try:
                    new_amount = float(entries[1].get().strip())
                except ValueError:
                    messagebox.showerror("Invalid Input", "Amount must be a valid number.")
                    return
                new_date_paid = entries[2].get().strip() or None
                new_deadline = entries[3].get().strip() or None
                new_student_num = entries[4].get().strip()

                try:
                    cursor.execute("""
                        UPDATE FEE SET description = %s, amount = %s, date_paid = %s, payment_deadline = %s, student_num = %s
                        WHERE fee_id = %s
                    """, (new_desc, new_amount, new_date_paid, new_deadline, new_student_num, fee_id))
                    conn.commit()
                    messagebox.showinfo("Success", "Fee updated successfully.")
                    edit_win.destroy()
                    refresh_table(search_var.get())
                except Exception as e:
                    conn.rollback()
                    messagebox.showerror("Error", f"Failed to update fee:\n{e}")

            tk.Button(edit_win, text="Save Changes", bg="#FFD6E8", font=("Segoe UI", 10, "bold"),
                    command=save_changes).grid(row=len(labels), column=0, columnspan=2, pady=15)

        
        top_frame = tk.Frame(content_frame, bg='#D6F0FF')
        top_frame.pack(fill='x', padx=10, pady=(10, 0))

        add_btn = tk.Button(top_frame, text="Add Fee", bg="#007083", fg="white", font=("Segoe UI", 10, "bold"), command=lambda: AddFee(content_frame, org_id)); add_btn.pack(side='right')



        search_label = tk.Label(top_frame, text="Search Fee Number:", bg='#D6F0FF', font=("Segoe UI", 10))
        search_label.pack(side='left')

        search_var = tk.StringVar()
        search_entry = tk.Entry(top_frame, textvariable=search_var, font=("Segoe UI", 10))
        search_entry.pack(side='left', padx=5)

        search_btn = tk.Button(top_frame, text="Search", bg="#FFD6E8", command=lambda: refresh_table(search_var.get()))
        search_btn.pack(side='left')

        def refresh_table(search_fee_id=None):
            for widget in content_frame.winfo_children():
                if widget != top_frame:
                    widget.destroy()

            try:
                sql = """
                SELECT fee_id, description, amount, date_paid, payment_deadline, student_num
                FROM FEE
                WHERE org_id = %s
                """
                params = [org_id]
                if search_fee_id:
                    sql += " AND CAST(fee_id AS CHAR) LIKE %s"
                    params.append(f"%{search_fee_id}%")
                cursor.execute(sql, params)
                rows = cursor.fetchall()
            except Exception as e:
                tk.Label(
                    content_frame,
                    text=f"Failed to load fees:\n{e}",
                    font=("Segoe UI", 11, "bold"),
                    fg="red",
                    bg="#FFF0F5"
                ).pack(pady=10)
                return

            if not rows:
                tk.Label(
                    content_frame,
                    text="No fees found.",
                    font=("Segoe UI", 11, "bold"),
                    fg="#007083",
                    bg="#EAF9FF"
                ).pack(pady=10)
                return

            content_frame.configure(bg="#D6F0FF")

            style = ttk.Style()
            style.theme_use('clam')
            style.configure("Treeview",
                            background="#FFD6E8",
                            foreground="#000000",
                            fieldbackground="#FFD6E8",
                            rowheight=25,
                            font=('Segoe UI', 10))
            style.configure("Treeview.Heading",
                            background="#D6F0FF",
                            foreground="#000000",
                            font=('Segoe UI', 10, 'bold'))

            tree_frame = tk.Frame(content_frame, bg="#D6F0FF")
            tree_frame.pack(padx=10, pady=10, fill='both', expand=True)

            tree = ttk.Treeview(tree_frame, columns=(
                "Fee ID", "Description", "Amount", "Date Paid", "Deadline", "Edit", "Delete"
            ), show='headings')

            columns = {
                "Fee ID": 80,
                "Description": 200,
                "Amount": 80,
                "Date Paid": 100,
                "Deadline": 100,
                "Edit": 60,
                "Delete": 60
            }

            for col, width in columns.items():
                tree.heading(col, text=col)
                tree.column(col, width=width, anchor='center' if col in ("Edit", "Delete") else 'w')

            for r in rows:
                fee_id = str(r[0])
                desc = r[1]
                amount = f"₱{r[2]:,.2f}"
                date_paid = r[3].strftime("%Y-%m-%d") if r[3] else "N/A"
                deadline = r[4].strftime("%Y-%m-%d") if r[4] else "N/A"
                values = (fee_id, desc, amount, date_paid, deadline, "Edit", "Delete")
                tree.insert("", "end", iid=fee_id, values=values)

            tree.pack(side='left', fill='both', expand=True)

            vsb = ttk.Scrollbar(tree_frame, orient="vertical", command=tree.yview)
            tree.configure(yscrollcommand=vsb.set)
            vsb.pack(side='right', fill='y')

            def on_tree_click(event):
                region = tree.identify("region", event.x, event.y)
                if region == "cell":
                    col = tree.identify_column(event.x)  # e.g. '#6' for Edit, '#7' for Delete
                    row_id = tree.identify_row(event.y)
                    if row_id:
                        fee_id = tree.item(row_id)['values'][0]
                        if col == "#6":  # Edit column
                            edit_fee(fee_id)
                        elif col == "#7":  # Delete column
                            delete_fee(fee_id)

            tree.bind("<Button-1>", on_tree_click)

        refresh_table()


    # # modify to show only for specific org
    # def ViewAllServes(content_frame, org_id):
    #     for widget in content_frame.winfo_children():
    #         widget.destroy()

    #     sql = """
    #     SELECT student_num, org_id, role, committee, status, academic_year, academic_sem
    #     FROM SERVES
    #     WHERE org_id = %s
    #     """
    #     cursor.execute(sql, (org_id,))
    #     rows = cursor.fetchall()

    #     if not rows:
    #         messagebox.showinfo("Membership Records", "No membership records found.")
    #         return

    #     header = f"{'Student Number':<15} | {'Org ID':<15} | {'Role':<15} | {'Committee':<15} | {'Status':<10} | {'Academic Year':<12} | {'Semester':<8}\n"
    #     separator = "-" * len(header) + "\n"
    #     display = header + separator

    #     for r in rows:
    #         display += f"{str(r[0]):<15} | {str(r[1]):<15} | {str(r[2]):<15} | {str(r[3]):<15} | {str(r[4]):<10} | {str(r[5]):<13} | {str(r[6]):<8}\n"

    #     text_widget = tk.Text(content_frame, wrap='none', height=20, width=100)
    #     text_widget.insert('1.0', display)
    #     text_widget.configure(state='disabled', font=('Courier New', 10))
    #     text_widget.pack(fill='both', expand=True)

    # def DeleteFee(content_frame, org_id):
    #     for widget in content_frame.winfo_children():
    #         widget.destroy()

    #     tk.Label(content_frame, text="Fee ID to Delete", bg='#D6F0FF').grid(row=0, column=0, sticky="e", pady=2)
    #     fee_id_entry = tk.Entry(content_frame)
    #     fee_id_entry.grid(row=0, column=1, pady=2)

    #     def confirm_delete():
    #         fee_id = fee_id_entry.get().strip()
    #         if not fee_id:
    #             messagebox.showwarning("Input needed", "Please enter the Fee ID to proceed.")
    #             return
            
    #         #check if fee exists for the given org_id
    #         cursor.execute("SELECT * FROM FEE WHERE fee_id = %s AND org_id = %s", (fee_id, org_id))
    #         fee = cursor.fetchone()
    #         if not fee:
    #             messagebox.showinfo("Info", f"No fee found with ID '{fee_id}' for your organization.")
    #             return

    #         confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete fee {fee_id}?")
    #         if not confirm:
    #             return

    #         try:
    #             cursor.execute("DELETE FROM FEE WHERE fee_id = %s AND org_id = %s", (fee_id, org_id))
    #             conn.commit()
    #             if cursor.rowcount > 0:
    #                 messagebox.showinfo("Success", "Fee deleted successfully!")
    #                 fee_id_entry.delete(0, tk.END)
    #             else:
    #                 messagebox.showinfo("Info", "No fee found with that ID.")
    #         except mysql.connector.Error as e:
    #             messagebox.showerror("Error", f"Failed to delete fee: {e}")
    #             conn.rollback()

    #     tk.Button(content_frame, text="Delete", bg="#FFD6E8", command=confirm_delete).grid(row=1, column=0, columnspan=2, pady=10)
 
    # def UpdateFee(content_frame, org_id):
    #     for widget in content_frame.winfo_children():
    #         widget.destroy()

    #     #hold list of members
    #     member_frame = tk.Frame(content_frame, bg="#D6F0FF")
    #     member_frame.pack(pady=10)

    #     #hold list of fees
    #     fee_frame = tk.Frame(content_frame, bg="#D6F0FF")
    #     fee_frame.pack(pady=10)

    #     #hold form
    #     form_frame = tk.Frame(content_frame, bg="#D6F0FF")
    #     form_frame.pack(pady=10)

    #     #show list of members using 
    #     try:
    #         cursor.execute("""
    #             SELECT DISTINCT m.student_num, m.fname, m.lname
    #             FROM MEMBER m
    #             JOIN FEE f ON m.student_num = f.student_num
    #             WHERE f.org_id = %s
    #             ORDER BY m.lname, m.fname
    #         """, (org_id,))
    #         members = cursor.fetchall()
    #     except Exception as e:
    #         messagebox.showerror("Error", f"Could not load members:\n{e}")
    #         return

    #     tk.Label(member_frame, text="Select a Member:", font=('Arial', 11, 'bold')).pack()

    #     for m in members:
    #         label = f"{m[1]} {m[2]}"
    #         tk.Button(member_frame, text=label, width=30, bg="#FFD6E8",
    #                 command=lambda sn=m[0]: show_fees(sn)).pack(pady=2)

    #     #show fees for selected member
    #     def show_fees(student_num):
    #         for widget in fee_frame.winfo_children():
    #             widget.destroy()
    #         for widget in form_frame.winfo_children():
    #             widget.destroy()

    #         try:
    #             cursor.execute("""
    #                 SELECT fee_id, description
    #                 FROM FEE
    #                 WHERE org_id = %s AND student_num = %s
    #             """, (org_id, student_num))
    #             fees = cursor.fetchall()
    #         except Exception as e:
    #             messagebox.showerror("Error", f"Could not load fees:\n{e}")
    #             return

    #         if not fees:
    #             tk.Label(fee_frame, text="No fees found for this member.").pack()
    #             return

    #         tk.Label(fee_frame, text="Select a Fee to Edit:", font=('Arial', 11, 'bold')).pack()

    #         for fee in fees:
    #             frame = tk.Frame(fee_frame)
    #             frame.pack(fill='x', pady=2)

    #             btn = tk.Button(frame, text=f"Fee ID: {fee[0]}", width=15, bg="#FFD6E8",
    #                             command=lambda fid=fee[0]: show_fee_form(fid))
    #             btn.pack(side='left', padx=5)

    #             tk.Label(frame, text=fee[1], anchor='w').pack(side='left', padx=5)

    #     #show edit form for selected fee
    #     def show_fee_form(fee_id):
    #         for widget in form_frame.winfo_children():
    #             widget.destroy()

    #         try:
    #             cursor.execute("""
    #                 SELECT amount, description, date_paid, payment_deadline
    #                 FROM FEE
    #                 WHERE fee_id = %s
    #             """, (fee_id,))
    #             data = cursor.fetchone()
    #         except Exception as e:
    #             messagebox.showerror("Error", f"Could not fetch fee data:\n{e}")
    #             return

    #         if not data:
    #             messagebox.showerror("Not Found", "Fee record not found.")
    #             return

    #         fields = [
    #             ("Amount", str(data[0])),
    #             ("Description", data[1] or ""),
    #             ("Date Paid (YYYY-MM-DD)", data[2] if data[2] else ""),
    #             ("Payment Deadline (YYYY-MM-DD)", data[3] if data[3] else "")
    #         ]
    #         entries = {}

    #         for i, (label, value) in enumerate(fields):
    #             tk.Label(form_frame, text=label, font=("Arial", 11), bg="#D6F0FF").grid(row=i, column=0, sticky="e", padx=5, pady=4)
    #             entry = tk.Entry(form_frame, font=("Arial", 11), width=30)
    #             entry.insert(0, value)
    #             entry.grid(row=i, column=1, padx=5, pady=4)
    #             entries[label] = entry

    #         #update logic
    #         def submit_fee_update():
    #             try:
    #                 amount = float(entries["Amount"].get().strip())
    #                 description = entries["Description"].get().strip()
    #                 date_paid = entries["Date Paid (YYYY-MM-DD)"].get().strip()
    #                 deadline = entries["Payment Deadline (YYYY-MM-DD)"].get().strip()

    #                 cursor.execute("""
    #                     UPDATE FEE
    #                     SET amount=%s, description=%s, date_paid=%s, payment_deadline=%s
    #                     WHERE fee_id = %s
    #                 """, (amount, description, date_paid or None, deadline or None, fee_id))
    #                 conn.commit()
    #                 messagebox.showinfo("Success", "Fee record updated successfully.")
    #             except Exception as e:
    #                 conn.rollback()
    #                 messagebox.showerror("Error", f"Update failed:\n{e}")

    #         # Submit button
    #         tk.Button(form_frame, text="Update", bg="#FFD6E8", font=("Arial", 11, "bold"),
    #                 command=submit_fee_update).grid(row=len(fields), column=0, columnspan=2, pady=10)

    # def ValidateDate(date_text):
    #     try:
    #         datetime.strptime(date_text, "%Y-%m-%d")
    #         return True
    #     except ValueError:
    #         return False


    def AddFee(content_frame, org_id):
        #clear UI
        for widget in content_frame.winfo_children():
            widget.destroy()

        #dictionary for storing text input fields
        entries = {}  

        #labels and field names
        row = 0

        #fee id
        tk.Label(content_frame, text="Fee ID", bg='#D6F0FF').grid(row=row, column=0, sticky="e", pady=2)
        fee_id_entry = tk.Entry(content_frame)
        fee_id_entry.grid(row=row, column=1, pady=2)
        entries["Fee ID"] = fee_id_entry
        row += 1

        #fee description
        tk.Label(content_frame, text="Fee Description", bg='#D6F0FF').grid(row=row, column=0, sticky="e", pady=2)
        fee_description_entry = tk.Entry(content_frame)
        fee_description_entry.grid(row=row, column=1, pady=2)
        entries["Fee Description"] = fee_description_entry
        row += 1

        #fee amount
        tk.Label(content_frame, text="Fee Amount (numeric)", bg='#D6F0FF').grid(row=row, column=0, sticky="e", pady=2)
        fee_amount_entry = tk.Entry(content_frame)
        fee_amount_entry.grid(row=row, column=1, pady=2)
        entries["Fee Amount"] = fee_amount_entry
        row += 1

        #date paid
        tk.Label(content_frame, text="Date Paid (YYYY-MM-DD)", bg='#D6F0FF').grid(row=row, column=0, sticky="e", pady=2)
        date_paid_entry = tk.Entry(content_frame)
        date_paid_entry.grid(row=row, column=1, pady=2)
        entries["Date Paid"] = date_paid_entry
        row += 1

        #payment deadline
        tk.Label(content_frame, text="Payment Deadline (YYYY-MM-DD)", bg='#D6F0FF').grid(row=row, column=0, sticky="e", pady=2)
        payment_deadline_entry = tk.Entry(content_frame)
        payment_deadline_entry.grid(row=row, column=1, pady=2)
        entries["Payment Deadline"] = payment_deadline_entry
        row += 1

        #student number
        tk.Label(content_frame, text="Student Number", bg='#D6F0FF').grid(row=row, column=0, sticky="e", pady=2)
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
                sql = """INSERT INTO FEE (fee_id, description, amount, date_paid, payment_deadline, student_num, org_id)
                    VALUES (%s, %s, %s, %s, %s, %s, %s)"""

                cursor.execute(sql, (fee_id, fee_description, fee_amount, date_paid, deadline, student_num, org_id))
                conn.commit()
                messagebox.showinfo("Success", "Fee added successfully!")
            except mysql.connector.Error as e:
                messagebox.showerror("Error", f"Failed to add fee: {e}")
                conn.rollback()

        #button to confirm and add fee
        tk.Button(content_frame, text="Submit", bg="#FFD6E8", command=submit_fee).grid(row=row, column=0, columnspan=2, pady=10)

   
    def run_query1(content_frame, org_id, cursor):
        for widget in content_frame.winfo_children():
            widget.destroy()

        
        search_frame = tk.Frame(content_frame, bg='#D6F0FF')
        search_frame.pack(fill='x', padx=10, pady=(10, 0))

        tk.Label(search_frame, text="Search Student Number:", bg='#D6F0FF', font=("Segoe UI", 10)).pack(side='left')
        search_var = tk.StringVar()
        search_entry = tk.Entry(search_frame, textvariable=search_var, font=("Segoe UI", 10))
        search_entry.pack(side='left', padx=5)
        search_btn = tk.Button(search_frame, text="Search", bg="#FFD6E8", command=lambda: refresh_table(search_var.get()))
        search_btn.pack(side='left')

        # Add Membership button
        add_btn = tk.Button(search_frame, text="Add Membership", bg="#89CFF0", font=("Segoe UI", 10, "bold"),
                            command=lambda: AddMembership(content_frame, org_id, cursor, refresh_table))
        add_btn.pack(side='right')

        def refresh_table(search_student_num=None):
            for widget in content_frame.winfo_children():
                if widget != search_frame:
                    widget.destroy()

            query = """
            SELECT m.student_num, m.fname, m.lname, s.role, s.status, m.sex, m.course, s.academic_year, s.committee
            FROM MEMBER m JOIN SERVES s ON m.student_num = s.student_num
            WHERE s.org_id = %s
            """
            params = [org_id]
            if search_student_num:
                query += " AND m.student_num LIKE %s"
                params.append(f"%{search_student_num}%")
            query += " ORDER BY s.role, s.status, m.sex, m.course, s.academic_year"

            try:
                cursor.execute(query, params)
                rows = cursor.fetchall()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to run query:\n{e}")
                return

            if not rows:
                messagebox.showinfo("Query", "No data found.")
                return

            style = ttk.Style()
            style.theme_use('clam')
            style.configure("Treeview",
                            background="#FFD6E8",
                            foreground="#000000",
                            fieldbackground="#FFD6E8",
                            rowheight=25,
                            font=('Segoe UI', 10))
            style.configure("Treeview.Heading",
                            background="#D6F0FF",
                            foreground="#000000",
                            font=('Segoe UI', 10, 'bold'))

            tree = ttk.Treeview(content_frame, columns=(
                "Stud No", "Name", "Role", "Status", "Sex", "Course", "Year", "Committee", "Edit", "Delete"
            ), show='headings', selectmode='none')

            columns = {
                "Stud No": 80,
                "Name": 160,
                "Role": 120,
                "Status": 80,
                "Sex": 50,
                "Course": 150,
                "Year": 60,
                "Committee": 120,
                "Edit": 50,
                "Delete": 60
            }

            for col, width in columns.items():
                tree.heading(col, text=col)
                tree.column(col, width=width, anchor='center' if col in ["Edit", "Delete"] else 'w')

            for r in rows:
                name = f"{r[1]} {r[2]}".strip()
                values = (r[0], name, r[3], r[4], r[5], r[6], r[7], r[8], "Edit", "Delete")
                tree.insert("", "end", values=values)

            vsb = ttk.Scrollbar(content_frame, orient="vertical", command=tree.yview)
            tree.configure(yscrollcommand=vsb.set)
            tree.pack(side='left', fill='both', expand=True, padx=10, pady=10)
            vsb.pack(side='right', fill='y')

            def on_tree_click(event):
                region = tree.identify("region", event.x, event.y)
                if region != "cell":
                    return

                col = tree.identify_column(event.x)
                row_id = tree.identify_row(event.y)
                if not row_id:
                    return

                values = tree.item(row_id, "values")
                student_num = values[0]

                if col == f"#{len(columns) - 1}":
                    def save_edit():
                        new_role = role_var.get().strip()
                        new_status = status_var.get().strip()
                        new_year = year_var.get().strip()
                        new_committee = committee_var.get().strip()

                        try:
                            cursor.execute("""
                                UPDATE SERVES 
                                SET role = %s, status = %s, academic_year = %s, committee = %s
                                WHERE student_num = %s AND org_id = %s
                            """, (new_role, new_status, new_year, new_committee, student_num, org_id))

                            conn.commit()
                            messagebox.showinfo("Success", "Membership updated successfully!")
                            edit_window.destroy()
                            refresh_table(search_var.get())
                        except Exception as e:
                            messagebox.showerror("Error", f"Failed to update membership:\n{e}")
                            conn.rollback()

                    current_role = values[2]
                    current_status = values[3]
                    current_year = values[6]
                    current_committee = values[7]

                    edit_window = tk.Toplevel(content_frame)
                    edit_window.title(f"Edit Membership for {student_num}")
                    edit_window.geometry("400x300")
                    edit_window.configure(bg='#D6F0FF')

                    tk.Label(edit_window, text="Role:", bg='#D6F0FF').grid(row=0, column=0, sticky='e', padx=10, pady=5)
                    role_var = tk.StringVar(value=current_role)
                    tk.Entry(edit_window, textvariable=role_var).grid(row=0, column=1, padx=10, pady=5)

                    tk.Label(edit_window, text="Status:", bg='#D6F0FF').grid(row=1, column=0, sticky='e', padx=10, pady=5)
                    status_var = tk.StringVar(value=current_status)
                    tk.Entry(edit_window, textvariable=status_var).grid(row=1, column=1, padx=10, pady=5)

                    tk.Label(edit_window, text="Academic Year:", bg='#D6F0FF').grid(row=2, column=0, sticky='e', padx=10, pady=5)
                    year_var = tk.StringVar(value=current_year)
                    tk.Entry(edit_window, textvariable=year_var).grid(row=2, column=1, padx=10, pady=5)

                    tk.Label(edit_window, text="Committee:", bg='#D6F0FF').grid(row=3, column=0, sticky='e', padx=10, pady=5)
                    committee_var = tk.StringVar(value=current_committee)
                    tk.Entry(edit_window, textvariable=committee_var).grid(row=3, column=1, padx=10, pady=5)

                    tk.Button(edit_window, text="Save", bg="#FFD6E8", command=save_edit).grid(row=4, column=0, columnspan=2, pady=15)


                elif col == f"#{len(columns)}":  # Delete
                    confirm = messagebox.askyesno("Confirm Delete", f"Delete membership of student {student_num} from organization?")
                    if not confirm:
                        return

                    try:
                        cursor.execute("DELETE FROM SERVES WHERE student_num = %s AND org_id = %s", (student_num, org_id))
                        conn.commit()
                        messagebox.showinfo("Deleted", f"Membership of student {student_num} deleted.")
                        refresh_table(search_var.get())
                    except Exception as e:
                        messagebox.showerror("Error", f"Failed to delete membership:\n{e}")
                        conn.rollback()

            tree.bind("<Button-1>", on_tree_click)

        
        refresh_table()

    def AddMembership(content_frame, org_id, cursor, refresh_callback):
        for widget in content_frame.winfo_children():
            widget.destroy()

        entries = {}

        baby_blue = "#89CFF0"
        baby_pink = "#FFB6C1"
        fg_color = "black"

        row = 0

        def add_label(text, r):
            tk.Label(content_frame, text=text, bg=baby_blue, fg=fg_color, font=("Arial", 11, "bold")).grid(row=r, column=0, sticky="e", padx=10, pady=5)

        def add_entry(r):
            entry = tk.Entry(content_frame, bg=baby_pink, fg=fg_color, font=("Arial", 11), relief="groove", bd=2)
            entry.grid(row=r, column=1, sticky="w", padx=10, pady=5)
            return entry

        # Student Number dropdown
        add_label("Student Number:", row)
        try:
            cursor.execute(""" 
                SELECT student_num FROM MEMBER 
                WHERE student_num NOT IN (
                    SELECT student_num FROM SERVES WHERE org_id = %s
                )
                """, (org_id,))
            students = [row[0] for row in cursor.fetchall()]
        except mysql.connector.Error as e:
            messagebox.showerror("Database Error", f"Failed to load student numbers: {e}")
            students = []

        student_num_var = tk.StringVar()
        student_num_dropdown = ttk.Combobox(content_frame, textvariable=student_num_var, values=students, state="readonly",
                                            font=("Arial", 11))
        student_num_dropdown.grid(row=row, column=1, sticky="w", padx=10, pady=5)
        entries["Student Number"] = student_num_dropdown
        row += 1

        # Role (text entry)
        add_label("Role:", row)
        role_entry = add_entry(row)
        entries["Role"] = role_entry
        row += 1

        # Committee (text entry)
        add_label("Committee:", row)
        committee_entry = add_entry(row)
        entries["Committee"] = committee_entry
        row += 1

        # Status dropdown
        add_label("Status:", row)
        valid_status = ["Active", "Inactive", "Expelled", "Suspended", "Alumni"]
        status_var = tk.StringVar()
        status_dropdown = ttk.Combobox(content_frame, textvariable=status_var, values=valid_status, state="readonly",
                                    font=("Arial", 11))
        status_dropdown.grid(row=row, column=1, sticky="w", padx=10, pady=5)
        entries["Status"] = status_dropdown
        row += 1

        # Academic Year (dropdown)
        add_label("Academic Year:", row)
        years = ["1st Year", "2nd Year", "3rd Year", "4th Year", "5th Year"]
        year_var = tk.StringVar()
        year_dropdown = ttk.Combobox(content_frame, textvariable=year_var, values=years, state="readonly",
                                    font=("Arial", 11))
        year_dropdown.grid(row=row, column=1, sticky="w", padx=10, pady=5)
        entries["Academic Year"] = year_dropdown
        row += 1

        # Buttons frame
        button_frame = tk.Frame(content_frame, bg=baby_blue)
        button_frame.grid(row=row, column=0, columnspan=2, pady=15)

        def save_new_member():
            snum = student_num_var.get()
            role = entries["Role"].get().strip()
            committee = entries["Committee"].get().strip()
            status = status_var.get()
            acad_year = year_var.get()

            # Validation
            if not snum:
                messagebox.showwarning("Input Error", "Please select a Student Number.")
                return
            if not role:
                messagebox.showwarning("Input Error", "Role cannot be empty.")
                return
            if not status:
                messagebox.showwarning("Input Error", "Please select a Status.")
                return
            if not acad_year:
                messagebox.showwarning("Input Error", "Please select an Academic Year.")
                return

            try:
                # Double check student not already in this org
                cursor.execute("SELECT COUNT(*) FROM SERVES WHERE student_num = %s AND org_id = %s", (snum, org_id))
                if cursor.fetchone()[0] > 0:
                    messagebox.showerror("Duplicate", "This student is already a member of the organization.")
                    return

                cursor.execute("""
                    INSERT INTO SERVES (student_num, org_id, role, committee, status, academic_year)
                    VALUES (%s, %s, %s, %s, %s, %s)
                """, (snum, org_id, role, committee, status, acad_year))
                conn.commit()
                messagebox.showinfo("Success", "New membership added successfully!")
                refresh_callback()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to add membership:\n{e}")
                conn.rollback()

        tk.Button(button_frame, text="Save", bg=baby_pink, font=("Arial", 12, "bold"), width=10, command=save_new_member).pack(side='left', padx=10)
        tk.Button(button_frame, text="Cancel", bg="#d3d3d3", font=("Arial", 12), width=10,
                command=refresh_callback).pack(side='left', padx=10)

        content_frame.update()

    # def DeleteMembership(content_frame, org_id):
    #     for widget in content_frame.winfo_children():
    #         widget.destroy()

    #     tk.Label(content_frame, text="Student Number", bg='#D6F0FF').grid(row=0, column=0, sticky="e", pady=2)
    #     student_num_entry = tk.Entry(content_frame)
    #     student_num_entry.grid(row=0, column=1, pady=2)

    #     def confirm_delete():
    #         student_num = student_num_entry.get().strip()
    #         if not student_num:
    #             messagebox.showwarning("Missing Input", "Student Number is required.")
    #             return

    #         confirm = messagebox.askyesno("Confirm Delete", f"Delete membership for student {student_num} in org {org_id}?")
    #         if not confirm:
    #             return

    #         try:
    #             sql = "DELETE FROM SERVES WHERE student_num = %s AND org_id = %s"
    #             cursor.execute(sql, (student_num, org_id))
    #             conn.commit()
    #             if cursor.rowcount > 0:
    #                 messagebox.showinfo("Success", "Membership record deleted.")
    #             else:
    #                 messagebox.showinfo("Not Found", "No matching record found.")
    #         except mysql.connector.Error as e:
    #             messagebox.showerror("Database Error", f"Failed to delete membership record: {e}")
    #             conn.rollback()

    #     tk.Button(content_frame, text="Delete", bg="#FFD6E8", command=confirm_delete).grid(row=1, column=0, columnspan=2, pady=10)

    # #function for editing membership record, ask for acad year, sem, and student num, fetch the modify
    # def UpdateMembership(content_frame, org_id):
    #     for widget in content_frame.winfo_children():
    #         widget.destroy()

    #     selection_frame = tk.Frame(content_frame, bg="#D6F0FF")
    #     selection_frame.pack(pady=10)

    #     form_frame = tk.Frame(content_frame)
    #     form_frame.pack(pady=10)

    #     #select academic year
    #     try:
    #         cursor.execute("SELECT DISTINCT academic_year FROM SERVES WHERE org_id = %s ORDER BY academic_year DESC", (org_id,))
    #         years = [row[0] for row in cursor.fetchall()]
    #     except Exception as e:
    #         messagebox.showerror("Error", f"Could not load academic years:\n{e}")
    #         return

    #     tk.Label(selection_frame, text="Select Academic Year:", bg='#D6F0FF', font=('Arial', 11, 'bold')).pack()
        
    #     #select sem from chosen year
    #     def show_semesters(selected_year):
    #         for widget in selection_frame.winfo_children():
    #             widget.destroy()

    #         tk.Label(selection_frame, text=f"Selected Year: {selected_year}", font=('Arial', 11, 'bold')).pack(pady=5)

    #         try:
    #             cursor.execute("SELECT DISTINCT academic_sem FROM SERVES WHERE org_id = %s AND academic_year = %s", (org_id, selected_year))
    #             semesters = [row[0] for row in cursor.fetchall()]
    #         except Exception as e:
    #             messagebox.showerror("Error", f"Could not load semesters:\n{e}")
    #             return

    #         tk.Label(selection_frame, text="Select Semester:", font=('Arial', 11, 'bold')).pack()
    #         for sem in semesters:
    #             tk.Button(selection_frame, text=sem, width=20, bg="#FFD6E8",
    #                     command=lambda s=sem, y=selected_year: show_students(y, s)).pack(pady=2)

    #     for year in years:
    #         tk.Button(selection_frame, text=year, width=20, bg="#FFD6E8",
    #                 command=lambda y=year: show_semesters(y)).pack(pady=2)

    #     #select student number from chosen sem and year
    #     def show_students(selected_year, selected_sem):
    #         for widget in selection_frame.winfo_children():
    #             widget.destroy()

    #         tk.Label(selection_frame, text=f"Year: {selected_year} | Sem: {selected_sem}", font=('Arial', 11, 'bold')).pack(pady=5)

    #         try:
    #             cursor.execute("""
    #                 SELECT s.student_num, m.fname, m.lname 
    #                 FROM SERVES s JOIN MEMBER m ON s.student_num = m.student_num
    #                 WHERE s.org_id = %s AND s.academic_year = %s AND s.academic_sem = %s
    #             """, (org_id, selected_year, selected_sem))
    #             students = cursor.fetchall()
    #         except Exception as e:
    #             messagebox.showerror("Error", f"Could not load students:\n{e}")
    #             return

    #         if not students:
    #             messagebox.showinfo("Info", "No students found.")
    #             return

    #         tk.Label(selection_frame, text="Select Student:", font=('Arial', 11, 'bold')).pack()

    #         for s in students:
    #             label = f"{s[1]} {s[2]}"  # Only first and last name shown
    #             tk.Button(selection_frame, text=label, width=35, bg="#FFD6E8",
    #                     command=lambda sn=s[0], y=selected_year, sem=selected_sem: edit_form(sn, y, sem)).pack(pady=2)

    #     #show edit form for membership
    #     def edit_form(student_num, year, sem):
    #         for widget in form_frame.winfo_children():
    #             widget.destroy()

    #         try:
    #             cursor.execute("""
    #                 SELECT role, committee, status
    #                 FROM SERVES
    #                 WHERE student_num = %s AND org_id = %s AND academic_year = %s AND academic_sem = %s
    #             """, (student_num, org_id, year, sem))
    #             data = cursor.fetchone()
    #         except Exception as e:
    #             messagebox.showerror("Error", f"Could not fetch membership:\n{e}")
    #             return

    #         if not data:
    #             messagebox.showerror("Not Found", "Membership record not found.")
    #             return

    #         fields = [("Role", data[0]), ("Committee", data[1]), ("Status", data[2])]
    #         entries = {}

    #         for i, (label, value) in enumerate(fields):
    #             tk.Label(form_frame, text=label, font=("Arial", 11)).grid(row=i, column=0, sticky="e", padx=5, pady=4)
    #             entry = tk.Entry(form_frame, font=("Arial", 11), width=30)
    #             entry.insert(0, value if value else "")
    #             entry.grid(row=i, column=1, padx=5, pady=4)
    #             entries[label] = entry
            
    #         #submit function
    #         def submit_update():
    #             values = {label: entry.get().strip() for label, entry in entries.items()}
    #             valid_status = ["Active", "Inactive", "Expelled", "Suspended", "Alumni"]
    #             valid_sem = ["1st", "2nd", "Midyear"]

    #             if values["Status"] not in valid_status:
    #                 messagebox.showwarning("Invalid Input", f"Status must be one of: {', '.join(valid_status)}")
    #                 return

    #             if sem not in valid_sem:
    #                 messagebox.showwarning("Invalid Input", f"Semester must be one of: {', '.join(valid_sem)}")
    #                 return

    #             try:
    #                 cursor.execute("""
    #                     UPDATE SERVES
    #                     SET role=%s, committee=%s, status=%s
    #                     WHERE student_num=%s AND org_id=%s AND academic_year=%s AND academic_sem=%s
    #                 """, (
    #                     values["Role"], values["Committee"], values["Status"],
    #                     student_num, org_id, year, sem
    #                 ))
    #                 conn.commit()
    #                 messagebox.showinfo("Success", "Membership record updated successfully.")
    #             except Exception as e:
    #                 conn.rollback()
    #                 messagebox.showerror("Error", f"Update failed:\n{e}")

    #         #update button
    #         tk.Button(form_frame, text="Update", bg="#D1E7DD", font=("Arial", 11, "bold"),
    #                 command=submit_update).grid(row=len(fields), column=0, columnspan=2, pady=10)




    def UpdateMember(content_frame, student_num): 
        #clear UI
        for widget in content_frame.winfo_children():
            widget.destroy()

        #fetch member details
        try:
            cursor.execute("SELECT * FROM MEMBER WHERE student_num = %s", (student_num,))
            member = cursor.fetchone()
        except Exception as e:
            messagebox.showerror("Database Error", f"Could not retrieve member: {e}")
            return

        if member is None:
            messagebox.showerror("Not Found", "Your member record was not found.")
            return

        # column layout
        fields = [
            ("Username", member[1]),
            ("Password", member[2]),
            ("First Name", member[3]),
            ("Middle Name", member[4]),
            ("Last Name", member[5]),
            ("Course", member[6]),
            ("Sex (M/F)", member[7])
        ]

        entries = {}

        #draw labels and input fields
        for i, (label_text, value) in enumerate(fields):
            tk.Label(content_frame, text=label_text, font=("Arial", 11)).grid(row=i, column=0, sticky="e", padx=10, pady=5)
            entry = tk.Entry(content_frame, show="*" if "Password" in label_text else None, font=("Arial", 11), width=30)
            entry.insert(0, value if value is not None else "") #in case null value
            entry.grid(row=i, column=1, padx=10, pady=5)
            entries[label_text] = entry

        #update function
        def submit_update():
            values = {label: entry.get().strip() for label, entry in entries.items()}

            sex = values["Sex (M/F)"].upper()
            if sex not in ["M", "F"]:
                messagebox.showwarning("Input Error", "Sex must be 'M' or 'F'.")
                return

            try:
                cursor.execute("""
                    UPDATE MEMBER 
                    SET member_username=%s, member_password=%s, fname=%s, mname=%s, lname=%s, course=%s, sex=%s
                    WHERE student_num=%s
                """, (
                    values["Username"], values["Password"], values["First Name"],
                    values["Middle Name"], values["Last Name"], values["Course"],
                    sex, student_num
                ))
                conn.commit()
                messagebox.showinfo("Success", "Your information was updated successfully.")
            except mysql.connector.Error as e:
                messagebox.showerror("Error", f"Update failed: {e}")
                conn.rollback()

        #update button
        tk.Button(content_frame, text="Update", font=("Arial", 11, "bold"), bg="#D1E7DD", fg="black",
                command=submit_update).grid(row=len(fields), column=0, columnspan=2, pady=20)



    # def UpdateMember(content_frame, student_num): 
    #     # Clear UI
    #     for widget in content_frame.winfo_children():
    #         widget.destroy()

    #     # Message label for feedback
    #     message_label = tk.Label(content_frame, text="", font=("Arial", 11))
    #     message_label.grid(row=0, column=0, columnspan=2, pady=(5, 15))

    #     # Fetch member details
    #     try:
    #         cursor.execute("SELECT * FROM MEMBER WHERE student_num = %s", (student_num,))
    #         member = cursor.fetchone()
    #     except Exception as e:
    #         message_label.config(text=f"Could not retrieve member: {e}")
    #         return

    #     if member is None:
    #         message_label.config(text="Your member record was not found.")
    #         return

    #     # Column layout
    #     fields = [
    #         ("Username", member[1]),
    #         ("Password", member[2]),
    #         ("First Name", member[3]),
    #         ("Middle Name", member[4]),
    #         ("Last Name", member[5]),
    #         ("Course", member[6]),
    #         ("Sex (M/F)", member[7])
    #     ]

    #     entries = {}

        
    #     for i, (label_text, value) in enumerate(fields, start=1):
    #         tk.Label(content_frame, text=label_text, font=("Arial", 11)).grid(row=i, column=0, sticky="e", padx=10, pady=5)
    #         entry = tk.Entry(content_frame, show="*" if "Password" in label_text else None, font=("Arial", 11), width=30)
    #         entry.insert(0, value if value is not None else "")
    #         entry.grid(row=i, column=1, padx=10, pady=5)
    #         entries[label_text] = entry


    #     def submit_update():
    #         values = {label: entry.get().strip() for label, entry in entries.items()}
    #         sex = values["Sex (M/F)"].upper()
    #         if sex not in ["M", "F"]:
    #             message_label.config(text="Sex must be 'M' or 'F'.")
    #             return

    #         try:
    #             cursor.execute("""
    #                 UPDATE MEMBER 
    #                 SET member_username=%s, member_password=%s, fname=%s, mname=%s, lname=%s, course=%s, sex=%s
    #                 WHERE student_num=%s
    #             """, (
    #                 values["Username"], values["Password"], values["First Name"],
    #                 values["Middle Name"], values["Last Name"], values["Course"],
    #                 sex, student_num
    #             ))
    #             conn.commit()
    #             message_label.config(text="Updated.")
    #         except mysql.connector.Error as e:
    #             conn.rollback()
    #             message_label.config(text=f"Update failed: {e}")

        
    #     tk.Button(content_frame, text="Update", font=("Arial", 11, "bold"), bg="#D1E7DD", fg="black",
    #             command=submit_update).grid(row=len(fields) + 1, column=0, columnspan=2, pady=20)


    def run_query(query, params=()):
        try:
            cursor.execute(query, params)
            rows = cursor.fetchall()
            return rows  
        except Exception as e:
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


   
    # def run_query1(content_frame, org_id, cursor):
    #     for widget in content_frame.winfo_children():
    #         widget.destroy()

    #     query = """
    #     SELECT m.student_num, m.fname, m.lname, s.role, s.status, m.sex, m.course, s.academic_year, s.committee
    #     FROM MEMBER m JOIN SERVES s ON m.student_num = s.student_num
    #     WHERE s.org_id = %s
    #     ORDER BY s.role, s.status, m.sex, m.course, s.academic_year
    #     """
    #     try:
    #         cursor.execute(query, (org_id,))
    #         rows = cursor.fetchall()
    #     except Exception as e:
    #         messagebox.showerror("Error", f"Failed to run query:\n{e}")
    #         return

    #     if not rows:
    #         messagebox.showinfo("Query", "No data found.")
    #         return

    #     content_frame.configure(bg='#D6F0FF')
    #     style = ttk.Style()
    #     style.theme_use('clam')
    #     style.configure("Treeview",
    #                     background="#FFD6E8",
    #                     foreground="#000000",
    #                     fieldbackground="#FFD6E8",
    #                     rowheight=25,
    #                     font=('Segoe UI', 10))
    #     style.configure("Treeview.Heading",
    #                     background="#D6F0FF",
    #                     foreground="#000000",
    #                     font=('Segoe UI', 10, 'bold'))

    #     tree = ttk.Treeview(content_frame, columns=(
    #         "Stud No", "Name", "Role", "Status", "Sex", "Course", "Year", "Committee", "Edit", "Delete"
    #     ), show='headings', selectmode='none')

    #     columns = {
    #         "Stud No": 80,
    #         "Name": 160,
    #         "Role": 120,
    #         "Status": 80,
    #         "Sex": 50,
    #         "Course": 150,
    #         "Year": 60,
    #         "Committee": 120,
    #         "Edit": 50,
    #         "Delete": 60
    #     }

    #     for col, width in columns.items():
    #         tree.heading(col, text=col)
    #         tree.column(col, width=width, anchor='center' if col in ["Edit", "Delete"] else 'w')

    #     for r in rows:
    #         name = f"{r[1]} {r[2]}".strip()
    #         values = (r[0], name, r[3], r[4], r[5], r[6], r[7], r[8], "Edit", "Delete")
    #         tree.insert("", "end", values=values)

    #     vsb = ttk.Scrollbar(content_frame, orient="vertical", command=tree.yview)
    #     tree.configure(yscrollcommand=vsb.set)
    #     tree.pack(side='left', fill='both', expand=True, padx=10, pady=10)
    #     vsb.pack(side='right', fill='y')

    #     def on_tree_click(event):
    #         region = tree.identify("region", event.x, event.y)
    #         if region != "cell":
    #             return

    #         col = tree.identify_column(event.x)
    #         row_id = tree.identify_row(event.y)
    #         if not row_id:
    #             return

    #         values = tree.item(row_id, "values")
    #         student_num = values[0]


    #         if col == f"#{len(columns) - 1}":  
                
    #             def save_edit():
    #                 new_role = role_var.get().strip()
    #                 new_status = status_var.get().strip()
    #                 new_year = year_var.get().strip()
    #                 new_committee = committee_var.get().strip()

    #                 try:
    #                     cursor.execute("""
    #                         UPDATE SERVES 
    #                         SET role = %s, status = %s, academic_year = %s, committee = %s
    #                         WHERE student_num = %s AND org_id = %s
    #                     """, (new_role, new_status, new_year, new_committee, student_num, org_id))
    #                     conn.commit()
    #                     messagebox.showinfo("Success", "Membership updated successfully!")
    #                     edit_window.destroy()
    #                     run_query1(content_frame, org_id, cursor)  
    #                 except Exception as e:
    #                     messagebox.showerror("Error", f"Failed to update membership:\n{e}")
    #                     conn.rollback()

                
    #             current_role = values[2]
    #             current_status = values[3]
    #             current_year = values[6]
    #             current_committee = values[7]

    #             edit_window = tk.Toplevel(content_frame)
    #             edit_window.title(f"Edit Membership for {student_num}")
    #             edit_window.geometry("350x250")
    #             edit_window.configure(bg='#D6F0FF')

    #             tk.Label(edit_window, text="Role:", bg='#D6F0FF').grid(row=0, column=0, sticky='e', padx=10, pady=5)
    #             role_var = tk.StringVar(value=current_role)
    #             tk.Entry(edit_window, textvariable=role_var).grid(row=0, column=1, padx=10, pady=5)

    #             tk.Label(edit_window, text="Status:", bg='#D6F0FF').grid(row=1, column=0, sticky='e', padx=10, pady=5)
    #             status_var = tk.StringVar(value=current_status)
    #             tk.Entry(edit_window, textvariable=status_var).grid(row=1, column=1, padx=10, pady=5)

    #             tk.Label(edit_window, text="Academic Year:", bg='#D6F0FF').grid(row=2, column=0, sticky='e', padx=10, pady=5)
    #             year_var = tk.StringVar(value=current_year)
    #             tk.Entry(edit_window, textvariable=year_var).grid(row=2, column=1, padx=10, pady=5)

    #             tk.Label(edit_window, text="Committee:", bg='#D6F0FF').grid(row=3, column=0, sticky='e', padx=10, pady=5)
    #             committee_var = tk.StringVar(value=current_committee)
    #             tk.Entry(edit_window, textvariable=committee_var).grid(row=3, column=1, padx=10, pady=5)

    #             tk.Button(edit_window, text="Save", bg="#FFD6E8", command=save_edit).grid(row=4, column=0, columnspan=2, pady=15)

    #         # Delete column is last (#10)
    #         elif col == f"#{len(columns)}":
    #             confirm = messagebox.askyesno("Confirm Delete", f"Delete membership of student {student_num} from organization?")
    #             if not confirm:
    #                 return

    #             try:
    #                 cursor.execute("DELETE FROM SERVES WHERE student_num = %s AND org_id = %s", (student_num, org_id))
    #                 conn.commit()
    #                 messagebox.showinfo("Deleted", f"Membership of student {student_num} deleted.")
    #                 run_query1(content_frame, org_id, cursor)  # refresh table
    #             except Exception as e:
    #                 messagebox.showerror("Error", f"Failed to delete membership:\n{e}")
    #                 conn.rollback()

    #     tree.bind("<Button-1>", on_tree_click)


    def query2(content_frame, org_id):
        for widget in content_frame.winfo_children():
            widget.destroy()

        selected_year = None
        selected_sem = None

        content_frame.configure(bg='#D6F0FF')

        results_frame = tk.Frame(content_frame, bg='#D6F0FF')
        results_frame.pack(fill='both', expand=True, pady=10)

        # same lang sa q1
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("Treeview",
                        background="#FFF0F5",
                        fieldbackground="#FFF0F5",
                        foreground="black",
                        rowheight=25,
                        font=('Segoe UI', 10))
        style.configure("Treeview.Heading",
                        background="#AEDFF7",
                        foreground="black",
                        font=('Segoe UI', 10, 'bold'))

        def show_results(rows):
            for widget in results_frame.winfo_children():
                widget.destroy()

            if not rows:
                tk.Label(results_frame, text="No records found.", bg='#D6F0FF').pack()
                return

            columns = ("Student Number", "First Name", "Last Name", "Role", "Year", "Semester")

            tree = ttk.Treeview(results_frame, columns=columns, show='headings')

            headings = [
                ("Student Number", 120),
                ("First Name", 100),
                ("Last Name", 100),
                ("Role", 150),
                ("Year", 80),
                ("Semester", 80),
            ]

            for col, width in headings:
                tree.heading(col, text=col)
                tree.column(col, width=width, anchor='w')

            for r in rows:
                if len(r) >= 6:
                    tree.insert('', 'end', values=(r[0], r[1], r[2], r[3], r[4], r[5]))

            vsb = ttk.Scrollbar(results_frame, orient="vertical", command=tree.yview)
            tree.configure(yscrollcommand=vsb.set)

            tree.pack(side='left', fill='both', expand=True, padx=10)
            vsb.pack(side='right', fill='y')

        def on_sem_selected(semester):
            # to display available sem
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
            # to display available year
            nonlocal selected_year
            selected_year = year

            for widget in results_frame.winfo_children():
                widget.destroy()

            semester_frame = tk.Frame(results_frame, bg='#D6F0FF')
            semester_frame.pack(pady=5)

            tk.Label(semester_frame, text="Select Semester:", bg='#D6F0FF', font=('Segoe UI', 10, 'bold')).pack(side='left', padx=5)

            semesters = ['1st', '2nd', 'midyear']
            for sem in semesters:
                btn = tk.Button(semester_frame,
                                text=sem,
                                command=lambda s=sem: on_sem_selected(s),
                                bg='#FFC1E3',
                                fg='black',
                                font=('Segoe UI', 9, 'bold'),
                                relief='ridge',
                                activebackground='#FF9FCF',
                                borderwidth=2,
                                padx=10,
                                pady=3)
                btn.pack(side='left', padx=5)

        
        tk.Label(results_frame, text="Select Academic Year:", bg='#D6F0FF', font=('Segoe UI', 10, 'bold')).pack(pady=5)

        query_years = """
            SELECT DISTINCT academic_year
            FROM SERVES
            WHERE org_id = %s
            ORDER BY academic_year DESC
        """
        academic_years = [row[0] for row in run_query(query_years, (org_id,))]

        if not academic_years:
            tk.Label(results_frame, text="No academic years found.", bg='#D6F0FF').pack()
            return

        year_buttons_frame = tk.Frame(results_frame, bg='#D6F0FF')
        year_buttons_frame.pack(pady=5)

        for year in academic_years:
            btn = tk.Button(year_buttons_frame,
                            text=year,
                            command=lambda y=year: on_year_selected(y),
                            bg='#FFD6E8',
                            fg='black',
                            font=('Segoe UI', 9, 'bold'),
                            relief='ridge',
                            activebackground='#8DD2F5',
                            borderwidth=2,
                            padx=10,
                            pady=3)
            btn.pack(side='left', padx=5)



    #View a member’s unpaid membership fees or dues for all their organizations (Member's POV).
    def query3(content_frame, student_num):
        for widget in content_frame.winfo_children():
            widget.destroy()

        try:
            query = """
            SELECT f.org_id, s.academic_year, s.academic_sem, f.amount, f.payment_deadline
            FROM FEE f
            JOIN SERVES s ON f.student_num = s.student_num AND f.org_id = s.org_id
            WHERE f.student_num = %s AND f.date_paid IS NULL
            """
            cursor.execute(query, (student_num,))
            rows = cursor.fetchall()
        except Exception as e:
            tk.Label(
                content_frame,
                text=f"Failed to load unpaid fees:\n{e}",
                font=("Segoe UI", 11, "bold"),
                fg="red",
                bg="#FFF0F5"
            ).pack(pady=10)
            return

        if not rows:
            tk.Label(
                content_frame,
                text="No unpaid fees found.",
                font=("Segoe UI", 11, "bold"),
                fg="#007083",
                bg="#EAF9FF"
            ).pack(pady=10)
            return

        content_frame.configure(bg="#D6F0FF")  

        style = ttk.Style()
        style.theme_use('clam')
        style.configure("Treeview",
                        background="#FFD6E8",
                        foreground="#000000",
                        fieldbackground="#FFD6E8",
                        rowheight=25,
                        font=('Segoe UI', 10))
        style.configure("Treeview.Heading",
                        background="#D6F0FF",    
                        foreground="#000000",
                        font=('Segoe UI', 10, 'bold'))


        # same lang sa q1
        tree = ttk.Treeview(content_frame, columns=(
            "Org ID", "Academic Year", "Semester", "Amount", "Deadline"
        ), show='headings')


        # for space 
        columns = {
            "Org ID": 80,
            "Academic Year": 120,
            "Semester": 80,
            "Amount": 100,
            "Deadline": 100
        }

        # print as table
        for col, width in columns.items():
            tree.heading(col, text=col)
            tree.column(col, width=width, anchor='w')

        for r in rows:
            org_id_val = str(r[0])
            year = str(r[1])
            sem = str(r[2])
            amount = f"₱{r[3]:,.2f}"
            deadline = r[4].strftime("%Y-%m-%d") if r[4] else "N/A"
            values = (org_id_val, year, sem, amount, deadline)
            tree.insert("", "end", values=values)

        vsb = ttk.Scrollbar(content_frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=vsb.set)
        tree.pack(side='left', fill='both', expand=True, padx=10, pady=10)
        vsb.pack(side='right', fill='y')





    # 4. View all executive committee members of a given org and academic year with specific roles
    def query4(content_frame, org_id, acad_year):
        for widget in content_frame.winfo_children():
            widget.destroy()

        content_frame.configure(bg='#D6F0FF') 

        btn_frame = tk.Frame(content_frame, bg='#D6F0FF')
        btn_frame.pack(pady=5, padx=10, fill='x')

        results_frame = ttk.Frame(content_frame)
        results_frame.pack(fill='both', expand=True, pady=10, padx=10)

        style = ttk.Style()
        style.theme_use('clam')
        style.configure("Treeview",
                        background="#FFD6E8", 
                        foreground="#000000",
                        fieldbackground="#FFD6E8",
                        rowheight=25,
                        font=('Segoe UI', 10))
        style.configure("Treeview.Heading",
                        background="#D6F0FF",  
                        foreground="#000000",
                        font=('Segoe UI', 10, 'bold'))

        btn_bg = "#FFD6E8" 
        btn_fg = "#131313" 
        btn_active_bg = "#FF8DAA"
        btn_font = ('Segoe UI', 10, 'bold')

        executive_roles = ['President', 'Vice President', 'Secretary']


        #display results
        def display_result(rows):
            for widget in results_frame.winfo_children():
                widget.destroy()

            if not rows: # if walang laman, ibig sabihin wala
                tk.Label(results_frame, text="No executive committee members found.",  bg="#D6F0FF",
                        font=('Segoe UI', 10)).pack(pady=10)
                return

            # else do this and present all deets
            tree = ttk.Treeview(results_frame, columns=(
                "Student Number", "First Name", "Last Name", "Role"
            ), show='headings')


            # kunin mo here for spacing
            columns = {
                "Student Number": 120,
                "First Name": 150,
                "Last Name": 150,
                "Role": 150
            }
            

            #print ujst the same as the mga nauna

            for col, width in columns.items():
                tree.heading(col, text=col)
                tree.column(col, width=width, anchor='w')

            for r in rows:
                tree.insert("", "end", values=(r[0], r[1], r[2], r[3]))

            vsb = ttk.Scrollbar(results_frame, orient="vertical", command=tree.yview)
            tree.configure(yscrollcommand=vsb.set)
            tree.pack(side='left', fill='both', expand=True)
            vsb.pack(side='right', fill='y')

        # select role
        def select_role(role):
            placeholders = ', '.join(['%s'])
            query = f"""
                SELECT m.student_num, m.fname, m.lname, s.role
                FROM MEMBER m
                JOIN SERVES s ON m.student_num = s.student_num
                WHERE s.org_id = %s AND s.academic_year = %s AND s.role = %s
                ORDER BY s.role
            """
            try:
                cursor.execute(query, (org_id, acad_year, role))
                rows = cursor.fetchall()
            except Exception as e:
                messagebox.showerror("Error", f"Failed:\n{e}")
                return

            display_result(rows)

        # if nasa execs ung role na pinili, then present it
        # executive_roles = ['President', 'Vice President', 'Secretary']
        for role in executive_roles:
            btn = tk.Button(
                btn_frame, text=role, width=16, font=btn_font,
                bg=btn_bg, fg=btn_fg, activebackground=btn_active_bg,
                relief='flat', bd=0,
                command=lambda r=role: select_role(r)
            )
            btn.pack(side='left', padx=5, pady=3)


    # 5. View all members with a given role (e.g. President) for all academic years in reverse chronological order
    def query5(content_frame, org_id):
        for widget in content_frame.winfo_children():
            widget.destroy()

        content_frame.configure(bg='#D6F0FF')  # Baby blue background

        btn_frame = tk.Frame(content_frame, bg='#D6F0FF')
        btn_frame.pack(pady=5)

        results_frame = tk.Frame(content_frame, bg='#D6F0FF')
        results_frame.pack(fill='both', expand=True, pady=10)

        style = ttk.Style()
        style.theme_use('clam')

        
        style.configure("Treeview", 
                        background="#FFD6E8",   
                        foreground="#000000",
                        fieldbackground="#FFD6E8",
                        rowheight=25,
                        font=('Segoe UI', 10))
        style.configure("Treeview.Heading", 
                        background="#D6F0FF",   
                        foreground="#000000",
                        font=('Segoe UI', 10, 'bold'))

        
        btn_bg = "#FFD6E8"
        btn_fg = "#131313"
        btn_active_bg = "#FF8DAA"  
        btn_font = ('Segoe UI', 10, 'bold')

        try:
            cursor.execute("SELECT DISTINCT role FROM SERVES WHERE org_id = %s ORDER BY role", (org_id,))
            roles = [row[0] for row in cursor.fetchall()]
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load roles:\n{e}")
            return

        if not roles:
            messagebox.showinfo("Info", "No roles found for this organization.")
            return

        tree = None 

        def display_result(rows):
            nonlocal tree
            for widget in results_frame.winfo_children():
                widget.destroy()

            if not rows: # if walang laman, then wala print
                tk.Label(results_frame, text="No records found.", bg='#D6F0FF', font=('Segoe UI', 10)).pack()
                return
            
            # else, present

            columns = ("Student Number", "First Name", "Last Name", "Academic Year")
            tree = ttk.Treeview(results_frame, columns=columns, show='headings')

            col_widths = {
                "Student Number": 120,
                "First Name": 150,
                "Last Name": 150,
                "Academic Year": 100,
            }


            # same peorcess
            for col in columns:
                tree.heading(col, text=col)
                tree.column(col, width=col_widths[col], anchor='w')

            for r in rows:
                tree.insert("", "end", values=(r[0], r[1], r[2], r[3]))

            vsb = ttk.Scrollbar(results_frame, orient="vertical", command=tree.yview)
            tree.configure(yscrollcommand=vsb.set)
            tree.pack(side='left', fill='both', expand=True, padx=10, pady=10)
            vsb.pack(side='right', fill='y')

        # input role
        def select_role(role):
            query = """
                SELECT m.student_num, m.fname, m.lname, s.academic_year
                FROM MEMBER m JOIN SERVES s ON m.student_num = s.student_num
                WHERE s.org_id = %s
                AND s.role = %s
                ORDER BY s.academic_year DESC
            """
            try:
                cursor.execute(query, (org_id, role))
                rows = cursor.fetchall()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to run query:\n{e}")
                return

            display_result(rows)

        # iterate 
        for r in roles:
            btn = tk.Button(
                btn_frame, text=r, width=20, font=btn_font,
                bg=btn_bg, fg=btn_fg, activebackground=btn_active_bg,
                relief='flat', bd=0,
                command=lambda role=r: select_role(role)
            )
            btn.pack(pady=3)

    # 6. View all late payments made by members of a given org for a semester & academic year
    def query6(content_frame, org_id, acad_sem, acad_year):
        
        for widget in content_frame.winfo_children():
            widget.destroy()

        content_frame.configure(bg='#D6F0FF')

        result_frame = ttk.Frame(content_frame)
        result_frame.pack(fill='both', expand=True, pady=10, padx=10)

        style = ttk.Style()
        style.theme_use('clam')
        style.configure("Treeview",
                        background="#FFD6E8",  
                        foreground="#000000",
                        fieldbackground="#FFD6E8",
                        rowheight=25,
                        font=('Segoe UI', 10))
        style.configure("Treeview.Heading",
                        background="#D6F0FF",  
                        foreground="#000000",
                        font=('Segoe UI', 10, 'bold'))

        # headers
        columns = (
            "Student Number", "First Name", "Last Name",
            "Fee ID", "Description", "Amount", "Date Paid", "Payment Deadline"
        )

        # input
        tree = ttk.Treeview(result_frame, columns=columns, show='headings')

            # dizes
        col_widths = {
            "Student Number": 120,
            "First Name": 130,
            "Last Name": 130,
            "Fee ID": 80,
            "Description": 200,
            "Amount": 80,
            "Date Paid": 110,
            "Payment Deadline": 120
        }

        #print
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=col_widths[col], anchor='w')

        try: #query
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
            tk.Label(result_frame, text="No late payments found for this organization in the specified semester and academic year.",
                    font=('Segoe UI', 10)).pack(pady=10)
            return

        for row in rows:
            # convert non to empty
            values = tuple(str(x) if x is not None else "" for x in row)
            tree.insert('', 'end', values=values)

        vsb = ttk.Scrollbar(result_frame, orient='vertical', command=tree.yview)
        tree.configure(yscrollcommand=vsb.set)
        tree.pack(side='left', fill='both', expand=True)
        vsb.pack(side='right', fill='y')



        # https://stackoverflow.com/questions/16996432/how-do-i-bind-the-enter-key-to-a-function-in-tkinter

    # 7. View percentage of active vs inactive members of an org for last n semesters

    def query7(content_frame, org_id):
        
        for widget in content_frame.winfo_children():
            widget.destroy()
        content_frame.configure(bg='#D6F0FF')

        
        label = tk.Label(content_frame, text="Enter number of semesters to include:",
                        font=("Segoe UI", 12), bg='#D6F0FF', fg="#000000")
        label.pack(pady=5)

        
        entry_n = tk.Entry(content_frame, width=10, font=('Segoe UI', 10),
                        bg="#FFFFFF", fg="#000000", relief=tk.SOLID, borderwidth=1)
        entry_n.pack(pady=5)

        
        table_frame = ttk.Frame(content_frame)
        table_frame.pack(fill='both', expand=True, pady=10, padx=10)

        
        vsb = ttk.Scrollbar(table_frame, orient="vertical")
        vsb.pack(side='right', fill='y')

        
        columns = ("Status", "Count", "Percentage")
        tree = ttk.Treeview(table_frame, columns=columns, show='headings', yscrollcommand=vsb.set, height=15)
        tree.pack(fill='both', expand=True)
        vsb.config(command=tree.yview)

        
        tree.column("Status", anchor='w', width=150)
        tree.column("Count", anchor='center', width=100)
        tree.column("Percentage", anchor='center', width=120)

        for col in columns:
            tree.heading(col, text=col, anchor='center')

        
        style = ttk.Style()
        style.theme_use("clam") 

        style.configure("Treeview",
                        background="#FFD6E8", 
                        foreground="#000000", 
                        fieldbackground="#FFD6E8",
                        rowheight=25,
                        font=('Segoe UI', 10))
        style.configure("Treeview.Heading",
                        background="#D6F0FF", 
                        foreground="#000000", 
                        font=('Segoe UI', 11, 'bold'))
        style.map('Treeview', background=[('selected', '#FFD6E8')], foreground=[('selected', '#000000')])
        

        def display_result(counts, active_pct, inactive_pct):
            
            for row in tree.get_children():
                tree.delete(row)

            active_count = counts.get('active', 0)
            inactive_count = counts.get('inactive', 0)

            tree.insert("", "end", values=("Active", active_count, f"{active_pct:.2f}%"))
            tree.insert("", "end", values=("Inactive", inactive_count, f"{inactive_pct:.2f}%"))

        def display_error(text):
            
            for row in tree.get_children(): # https://stackoverflow.com/questions/28685048/python-tkinter-treeview-iterating-get-children-output
                tree.delete(row)
            
            tree.insert("", "end", values=(text, "", ""))

        def on_enter(event=None):
            n_str = entry_n.get()
            if not n_str.isdigit():
                display_error("Please enter a valid integer number of semesters.")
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

            try:
                counts_raw = run_query(count_query, (org_id, org_id))

                status_counts = {}
                total_members = 0
                for row in counts_raw:
                    status = row[0].lower()
                    count = int(row[1])
                    status_counts[status] = count
                    total_members += count

                active_count = status_counts.get('active', 0)
                inactive_count = status_counts.get('inactive', 0)

                active_pct = (active_count / total_members) * 100 if total_members > 0 else 0
                inactive_pct = (inactive_count / total_members) * 100 if total_members > 0 else 0

                display_result(status_counts, active_pct, inactive_pct)

            except Exception as e:
                display_error(f"An error occurred: {e}")

        entry_n.bind('<Return>', on_enter)


    def query8(content_frame, org_id):
        
        for widget in content_frame.winfo_children():
            widget.destroy()
        content_frame.configure(bg='#D6F0FF')  

        
        input_frame = tk.Frame(content_frame, bg='#D6F0FF')
        input_frame.pack(fill='x', pady=5, padx=10)

        
        tk.Label(input_frame, text="Enter cutoff date (YYYY-MM-DD):",
                font=('Segoe UI', 11), bg='#D6F0FF', fg='#000000').pack(anchor='w')


        date_entry = tk.Entry(input_frame, font=('Segoe UI', 10), bg='#FFFFFF', fg='#000000',
                            relief=tk.SOLID, borderwidth=1)
        date_entry.pack(pady=5, fill='x')

       
        btn_bg = "#D6F0FF"
        btn_fg = "#131313"  
        btn_active_bg = "#FF8DAA"  
        btn_font = ('Segoe UI', 10, 'bold')

        submit_btn = tk.Button(input_frame, text="Submit", font=btn_font,
                            bg=btn_bg, fg=btn_fg, activebackground=btn_active_bg,
                            relief='flat', bd=0)
        submit_btn.pack(pady=5)

        
        result_frame = ttk.Frame(content_frame)
        result_frame.pack(fill='both', expand=True, pady=10, padx=10)

        
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TFrame", background='#D6F0FF')
        style.configure("Vertical.TScrollbar", background='#FFD6E8')

        def display_result(text):
            
            for w in result_frame.winfo_children():
                w.destroy()

            
            text_widget = tk.Text(result_frame, wrap='none', height=20,
                                font=('Courier New', 10), bg='#FFD6E8', fg='#000000',
                                relief=tk.SOLID, borderwidth=1)
            text_widget.insert('1.0', text)
            text_widget.configure(state='disabled')
            text_widget.pack(side='left', fill='both', expand=True)

            vsb = ttk.Scrollbar(result_frame, orient='vertical', command=text_widget.yview)
            vsb.pack(side='right', fill='y')
            text_widget.configure(yscrollcommand=vsb.set)

        def on_submit():
            date_input = date_entry.get()

            query = """
                SELECT m.student_num, m.fname, m.lname, s.academic_year, s.academic_sem
                FROM MEMBER m
                JOIN SERVES s ON m.student_num = s.student_num
                WHERE s.org_id = %s
                AND s.status = 'Alumni'
                AND STR_TO_DATE(
                    CASE s.academic_sem
                        WHEN '1st' THEN CONCAT(LEFT(s.academic_year, 4), '-08-01')
                        WHEN '2nd' THEN CONCAT(RIGHT(s.academic_year, 4), '-01-01')
                        WHEN 'Midyear' THEN CONCAT(RIGHT(s.academic_year, 4), '-06-01')
                    END,
                    '%Y-%m-%d'
                ) <= DATE(%s)
                ORDER BY m.lname, m.fname
            """
            try:
                cursor.execute(query, (org_id, date_input))
                rows = cursor.fetchall()
                if not rows:
                    display_result("No alumni found as of the given date.")
                    return

                header = f"{'Student Number':<15} | {'First Name':<15} | {'Last Name':<15} | {'Academic Year':<15} | {'Semester':<10}"
                separator = "-" * len(header)
                display = header + "\n" + separator + "\n"

                for r in rows:
                    display += f"{r[0]:<15} | {r[1]:<15} | {r[2]:<15} | {r[3]:<15} | {r[4]:<10}\n"

                display_result(display)
            except Exception as e:
                display_result(f"Error fetching alumni data:\n{e}")

        submit_btn.config(command=on_submit)


    def query9(content_frame, org_id):
        
        for widget in content_frame.winfo_children():
            widget.destroy()
        content_frame.configure(bg='#D6F0FF')

        input_frame = tk.Frame(content_frame, bg='#D6F0FF')
        input_frame.pack(fill='x', pady=5, padx=10)

        result_frame = ttk.Frame(content_frame)
        result_frame.pack(fill='both', expand=True, pady=10, padx=10)

        tk.Label(input_frame, text="Enter cutoff date (YYYY-MM-DD):",
                font=('Segoe UI', 11), bg='#D6F0FF', fg='#000000').pack(anchor='w')

        date_entry = tk.Entry(input_frame, font=('Segoe UI', 10), bg='#FFFFFF', fg='#000000',
                            relief=tk.SOLID, borderwidth=1)
        date_entry.pack(pady=5, fill='x')

        btn_bg="#D6F0FF"
        btn_fg = "#131313"
        btn_active_bg = "#FF8DAA"
        btn_font = ('Segoe UI', 10, 'bold')

        submit_btn = tk.Button(input_frame, text="Submit", font=btn_font,
                            bg=btn_bg, fg=btn_fg, activebackground=btn_active_bg,
                            relief='flat', bd=0)
        submit_btn.pack(pady=5)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TFrame", background='#D6F0FF')
        style.configure("Vertical.TScrollbar", background='#FFD6E8')

        # https://www.youtube.com/watch?v=0WafQCaok6g
        # https://www.google.com/url?sa=t&source=web&rct=j&opi=89978449&url=https://www.youtube.com/watch%3Fv%3DwxuejyQeZgc&ved=2ahUKEwjQ7Kfw_sONAxUkcGwGHYulBLgQwqsBegQIFxAF&usg=AOvVaw2z7vTTRNxIv7ZYsx9iu4Ps
        # https://ttkthemes.readthedocs.io/en/latest/themes.html

        def display_result(text):
            for w in result_frame.winfo_children():
                w.destroy()
            text_widget = tk.Text(result_frame, wrap='none', height=10,
                                font=('Courier New', 12), bg='#FFD6E8', fg='#000000',
                                relief=tk.SOLID, borderwidth=1)
            text_widget.insert('1.0', text)
            text_widget.configure(state='disabled')
            text_widget.pack(side='left', fill='both', expand=True)
            # https://www.geeksforgeeks.org/python-pack-method-in-tkinter/

            vsb = ttk.Scrollbar(result_frame, orient='vertical', command=text_widget.yview)
            vsb.pack(side='right', fill='y')
            text_widget.configure(yscrollcommand=vsb.set)


        # https://www.google.com/url?sa=t&source=web&rct=j&opi=89978449&url=https://stackoverflow.com/questions/40526496/vertical-scrollbar-for-frame-in-tkinter-python&ved=2ahUKEwixk4GZ_8ONAxUcUGcHHZh8NuwQFnoECBsQAQ&usg=AOvVaw2dX-1ov5rAQn_av7GeEm2h
        # https://www.google.com/url?sa=t&source=web&rct=j&opi=89978449&url=https://www.tutorialspoint.com/python/tk_pack.htm&ved=2ahUKEwixk4GZ_8ONAxUcUGcHHZh8NuwQFnoECBMQAQ&usg=AOvVaw23k1eYXvJ6kIOX1uZd00YQ
    
        def on_submit():
            date_input = date_entry.get()
            query = """
                SELECT 
                    SUM(CASE WHEN date_paid IS NULL OR date_paid > %s THEN amount ELSE 0 END) AS total_unpaid,
                    SUM(CASE WHEN date_paid IS NOT NULL AND date_paid <= %s THEN amount ELSE 0 END) AS total_paid
                FROM FEE
                WHERE org_id = %s
            """
            try:
                cursor.execute(query, (date_input, date_input, org_id))
                result = cursor.fetchone()
                if result:
                    unpaid, paid = result
                    unpaid = unpaid if unpaid is not None else 0.0
                    paid = paid if paid is not None else 0.0
                    display_result(f"Total Unpaid: {unpaid:.2f}\nTotal Paid: {paid:.2f}")
                else:
                    display_result("No data found.")
            except Exception as e:
                display_result(f"Error fetching fee totals:\n{e}")

        submit_btn.config(command=on_submit)


    def query10(content_frame, org_id):
        for widget in content_frame.winfo_children():
            widget.destroy()
        content_frame.configure(bg='#D6F0FF')

        controls_frame = tk.Frame(content_frame, bg='#D6F0FF')
        controls_frame.pack(fill='x', pady=5, padx=10)

        result_frame = ttk.Frame(content_frame)
        result_frame.pack(fill='both', expand=True, pady=10, padx=10)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TFrame", background='#D6F0FF')
        style.configure("Vertical.TScrollbar", background='#FFD6E8')

        def display_result(text):
            for w in result_frame.winfo_children():
                w.destroy()
            text_widget = tk.Text(result_frame, wrap='none', height=15,
                                font=('Courier New', 11), bg='#FFD6E8', fg='#000000',
                                relief=tk.SOLID, borderwidth=1)
            text_widget.insert('1.0', text)
            text_widget.configure(state='disabled')
            text_widget.pack(side='left', fill='both', expand=True)

            vsb = ttk.Scrollbar(result_frame, orient='vertical', command=text_widget.yview)
            vsb.pack(side='right', fill='y')
            text_widget.configure(yscrollcommand=vsb.set)

        try:
            cursor.execute("""
                SELECT DISTINCT academic_year
                FROM SERVES
                WHERE org_id = %s
                ORDER BY academic_year DESC
            """, (org_id,))
            years = [row[0] for row in cursor.fetchall()]
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load academic years:\n{e}")
            return

        if not years:
            messagebox.showinfo("Info", "No academic years found.")
            return

        label_font = ("Segoe UI", 13)
        btn_font = ('Segoe UI', 10, 'bold')
        btn_bg = "#FFD6E8"
        btn_fg = "#131313"
        btn_active_bg = "#FF8DAA"

        tk.Label(controls_frame, text="Select academic year:", font=label_font,
                bg='#D6F0FF', fg='#000000').pack(anchor='w')

        year_buttons_frame = tk.Frame(controls_frame, bg='#D6F0FF')
        year_buttons_frame.pack(anchor='w', pady=5)

        semester_label = tk.Label(controls_frame, text="", font=label_font, bg='#D6F0FF', fg='#000000')
        semester_label.pack(anchor='w')

        semester_buttons_frame = tk.Frame(controls_frame, bg='#D6F0FF')
        semester_buttons_frame.pack(anchor='w')

        def on_year_selected(acad_year):
            for w in semester_buttons_frame.winfo_children():
                w.destroy()
            for w in result_frame.winfo_children():
                w.destroy()

            semester_label.config(text=f"Year: {acad_year} — Select semester:")

            semesters = ['1st', '2nd', 'Midyear']
            for sem in semesters:
                btn = tk.Button(semester_buttons_frame, text=sem, width=10,
                                font=btn_font, bg=btn_bg, fg=btn_fg,
                                activebackground=btn_active_bg, relief='flat', bd=0,
                                command=lambda s=sem: on_sem_selected(acad_year, s))
                btn.pack(side='left', padx=3)

        def on_sem_selected(acad_year, acad_sem):
            query = """
                SELECT m.student_num, m.fname, m.lname, SUM(f.amount) AS total_debt
                FROM FEE f
                JOIN SERVES s ON f.student_num = s.student_num AND f.org_id = s.org_id
                JOIN MEMBER m ON m.student_num = s.student_num
                WHERE s.org_id = %s
                AND s.academic_sem = %s
                AND s.academic_year = %s
                AND f.date_paid IS NULL
                GROUP BY m.student_num, m.fname, m.lname
                ORDER BY total_debt DESC
                LIMIT 1
            """
            try:
                cursor.execute(query, (org_id, acad_sem, acad_year))
                top_debtor = cursor.fetchone()

                if not top_debtor:
                    display_result("No unpaid fees found for this semester.")
                    return

                labels = ["Student Number", "First Name", "Last Name", "Total Debt"]
                header = f"{labels[0]:<15} | {labels[1]:<15} | {labels[2]:<15} | {labels[3]:<12}\n"
                separator = "-" * len(header) + "\n"
                display = header + separator

                display += f"{top_debtor[0]:<15} | {top_debtor[1]:<15} | {top_debtor[2]:<15} | {top_debtor[3]:<12}\n"

                display_result(display)

            except Exception as e:
                display_result(f"Error fetching debt info:\n{e}")

        for year in years:
            btn = tk.Button(year_buttons_frame, text=year, width=10,
                            font=btn_font, bg=btn_bg, fg=btn_fg,
                            activebackground=btn_active_bg, relief='flat', bd=0,
                            command=lambda y=year: on_year_selected(y))
            btn.pack(side='left', padx=3)
            


    root.mainloop()


if __name__ == "__main__":
    UI()



# https://docs.python.org/3/library/tkinter.ttk.html
# https://docs.python.org/3/library/tkinter.ttk.html
# https://www.pythontutorial.net/tkinter/tkinter-frame/
# https://www.pythontutorial.net/tkinter/tkinter-treeview/