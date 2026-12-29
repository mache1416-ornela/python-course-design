//Student Management System (V10.0)

A clean, menu-driven console application developed in pure Python.
This system manages student records in temporary memory and supports basic CRUD operations. It follows a modular programming style, so each task is handled by a separate function. No external libraries, databases, or additional installations are required.

//Author Information

- "Author:" Tianxinrui
- "Major:" Computer Science
- "Group:" Group 2

//Table of Contents

- Project Overview
- Core Features
- System Design
- Requirements
- Installation & Execution
- Program Flow
- Sample Output
- Troubleshooting Guide
- Programming Concepts used
- Suggested Improvements
- Known Limitations

 //Project Overview

The Student Management System is a simple terminal-based application for storing and managing student information. It allows users to add, delete, update, and view student records through a text menu.
This project is designed for learning purposes and demonstrates how Python functions, lists, dictionaries, loops, and user input can be combined to create a complete interactive application.

 //Core Features

 Icon         Feature                                        Description 

➕         "Add Student"              Collect the student’s name, gender, and phone number, then store the record. 
🗑️         "Delete Student"           Remove a student record using the displayed serial number. 
✏️         "Update Student"           Change the name, gender, or phone number of an existing student. 
📄         "View Students"            Display all stored records in a readable table format. 
🚪         "Confirm Exit"             Ask the user to confirm before closing the program. 
🧱         "Modular Design"           Each operation is placed in its own function for easier maintenance. 
📭         "Empty List Handling"      Show a message when no student records are available. 

//System Design

The program uses one global list named `stu_info`.
Each student is stored as a dictionary inside this list:
{
    "name": "mache",
    "sex": "Female",
    "phone": "15180031980"
}

//Function Responsibilities

Function                                            Purpose 
"print_menu()"                        Display the main menu and available options. 
"add_stu_info()"                      Collect student details and append the new record. 
"del_stu_info()"                      Remove a selected student from the list. 
"modify_stu_info()"                   Replace the details of an existing student. 
"show_stu_info()"                     Loop through the list and print all student records. 
"main()"                              Control the program flow and handle menu selections. 

 //Data Flow

User Input
    ↓
Main Menu
    ↓
Selected Function
    ↓
Student List / Dictionary
    ↓
Display Result or Confirm Exit

 //Requirements


Software      Minimum Version 
Python        3.0 or higher 
No third-party packages are required. The program uses only basic Python syntax and built-in features.

//Installation & Execution

Step 1: Save the Source Code

Copy the Python code into a file with a `.py` extension,
for example:student_management.py

Step 2: Open a Terminal or IDE
Use any of the following:
- Command Prompt
- PowerShell
- Terminal
- Visual Studio Code
- PyCharm
- Another Python IDE

Step 3: Navigate to the Project Folder
cd path/to/your/project


Step 4: Run the Program
python student_management.py

// Program Flow

- The program starts and displays the main menu.
- The user enters a number corresponding to an operation.
- The program calls the matching function.
- The selected operation is performed.
- The main menu appears again after the operation is completed.
- If the user selects `0`, the program asks for exit confirmation.
- Enter `yes` to exit or `no` to return to the menu.

 //Sample Output

============================================
Student Management System V10.0
1. Add Student Information
2. Delete Student Information
3. Edit Student Information
4. Query all student information
0. Exit the system
============================================

Please enter the number corresponding to the function: 1
Please enter the new student's name: mache
Please enter the new student's gender: Female
Please enter the new student's mobile number: 15180031980
Added successfully!

Please enter the number corresponding to the function: 4
Student Information is as follows:
============================================
No.   Name    Gender   Phone Number
1     mache   Female   15180031980
============================================

Please enter the number corresponding to the function: 0
Are you sure you want to quit? (yes/no): no

//Debugging Checklist


 Problem Possible                Cause                                   Solution 

'NameError'    A function or variable was not defined.  Check spelling and make sure all functions are defined. 
'ValueError'   The user entered text instead of a number. Add integer input validation. 
'IndexError'   The selected student number does not exist.  Check whether the number is within the list range. 
'Empty-list error' The user tried to delete or edit before adding a student.  Display an appropriate message when the list is empty. 
'Program exits unexpectedly'  The exit confirmation was not handled correctly.  Verify that 'yes' and 'no' are compared correctly. 
'Changes disappear after closing'  Data is stored only in memory.  Add file or database storage in a future version. 


 //Programming Concepts Used

- Functions: Organize each operation into a separate block of code.
- Lists: Store multiple student records.
- Dictionaries: Store the name, gender, and phone number of each student.
- Loops: Display all records and keep the program running.
- Conditional Statements: Handle menu choices and exit confirmation.
- User Input: Receive information from the keyboard.
- Type Conversion: Convert numeric input from strings to integers.
- Indexing: Access student records using their position in the list.

//Project Summary

This project provides a simple and understandable example of a menu-driven Python application. It demonstrates how data can be organized using lists and dictionaries while keeping the code modular and easy to maintain.

The current version is suitable for learning and small-scale practice. With input validation and file storage, it can become a more reliable student management tool.
