# Gym Management System

A simple project made using **Python** and **MySQL**.
It is used to manage gym members, trainers, classes and memberships.

## What it can do
- Add members, trainers, classes and memberships
- View all members, trainers, classes and memberships

## Tables
- members (member_id, name, age, phone)
- trainers (trainer_id, name, specialization, phone)
- classes (class_id, name, schedule, trainer_id)
- memberships (membership_id, member_id, class_id, start_date, end_date)

## How to run
1. Install MySQL and start it.
2. Install the connector:
   
   pip install mysql-connector-python
   
3. Open "gym_management_system.py" and put your MySQL password in the "PASSWORD" line at the top.
4. Run the program:
   
   python gym_management_system.py
   
5. Follow the menu on the screen. Dates must be in YYYY-MM-DD format.

The database gym_db and all tables are created automatically.

## Requirements
- Windows 10 or above
- Python 3.12
- MySQL
