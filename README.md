# Employee_Management_System
Project Overview

The Employee Management System is a Python-based application developed using Object-Oriented Programming (OOP) principles and PostgreSQL. It helps manage employee information, including employee records, salaries, and department details.

The application uses PostgreSQL as its relational database and Psycopg2 to establish connectivity between Python and the database.

Technologies Used

Programming Language: Python

Database: PostgreSQL

Database Connectivity: Psycopg2

Concepts: Object-Oriented Programming (OOP)

Tools: VS Code, Git, GitHub

Features

Add new employee records.

View employee information.

Update existing employee details.

Delete employee records.

Manage employee salary and department information.

Perform database operations using SQL queries.

Maintain persistent data storage using PostgreSQL.

Apply database constraints to maintain data integrity.

Project Structure

Employee_Management_System/
│
├── main.py
├── database.py
├── requirements.txt
├── README.md
└── .gitignore

Note: Update the file structure according to your actual project files.

Prerequisites

Make sure you have installed:

Python 3.x

PostgreSQL

Visual Studio Code (VS Code)

Git

Installation and Setup

1. Clone the Repository

git clone https://github.com/AnkitRai991/Employee_Management_System.git

2. Navigate to Project Directory

cd Employee_Management_System

3. Create a Virtual Environment

python -m venv venv

Activate the environment:

Windows:

venv\Scripts\activate

4. Install Dependencies

pip install psycopg2-binary

5. Create PostgreSQL Database

Open PostgreSQL or pgAdmin and execute:

CREATE DATABASE employee_management;

6. Configure Database Connection

Configure your PostgreSQL connection in the Python application:

import psycopg2

connection = psycopg2.connect(
    host="localhost",
    database="employee_management",
    user="postgres",
    password="YOUR_POSTGRES_PASSWORD",
    port="5432"
)

Replace YOUR_POSTGRES_PASSWORD with your PostgreSQL password.

Security Note: Do not upload your actual database password or other credentials to GitHub. Use environment variables for sensitive information.

7. Run the Application

python main.py

Replace main.py with your actual entry-point filename if different.

OOP Concepts Implemented

This project demonstrates the four fundamental principles of Object-Oriented Programming:

Encapsulation: Organizing employee data and related operations within classes.

Inheritance: Reusing functionality through class inheritance.

Polymorphism: Supporting different implementations of methods.

Abstraction: Hiding implementation details and exposing essential functionality.

Database Operations

The project uses PostgreSQL and SQL queries to perform:

INSERT – Add employee records.

SELECT – Retrieve employee records.

UPDATE – Modify employee information.

DELETE – Remove employee records.

JOIN – Retrieve related employee and department information.

Aggregate Functions – Perform salary-related calculations.

Learning Outcomes

Through this project, I gained practical experience in:

Python programming and OOP concepts.

PostgreSQL database management.

Python and PostgreSQL integration using Psycopg2.

CRUD operations and SQL queries.

Database constraints and data integrity.

Handling database connections and application errors.

Author

Ankit Rai

GitHub: https://github.com/AnkitRai991

LinkedIn: https://linkedin.com/in/ankit-rai-software-engineer

If you find this project useful, feel free to explore the repository and share your feedback!
