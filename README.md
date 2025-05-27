CMSC 127 ST15L Project
App Name: IskxView
Members:
Conde, Jeoff Nathaniel M.
Samonte, Krizshna Yvonne H.
Tuazon, Sam Kelvin T.

This application is a functioning management system for student organizations. It is designed to streamline the management of student organizations, it's members, and the fees associated with members. It can process key functions such as adding, deleting, updating, and searching for members, tracking their roles, tracking their status in organizations, and adding, deleting, and managing member fees. The application also has specific reports such as viewing members with unpaid fees, or viewing all members of a specific role.

Installation Guide:
1. Make sure Python is installed
2. Install pip
3. Install mysqlconnect with "pip install mysql-connector-python"

How to Use:

In the MariaDB Terminal:
1. Locate membership_system.sql
2. Log in with the root user
3. Create database with "source membership_system.sql;"
4. Create a new user with "CREATE USER '127project'@'localhost' IDENTIFIED BY '127';"
5. Give full access to membership_system database with "GRANT ALL PRIVILEGES ON membership_system.* TO '127project'@'localhost';"
6. Apply changes with "FLUSH PRIVILEGES;"
7. Exit 


In the Python Terminal:
1. Locate databaseapp.py
2. Type "python main.py" to open the GUI
3. Proceed with using the application.