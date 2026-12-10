import mysql.connector

# Change these if your MySQL has a different username or password
HOST = "localhost"
USER = "root"
PASSWORD = ""


def connect_to_database():
    """Connect to MySQL database."""
    try:
        conn = mysql.connector.connect(
            host=HOST,
            user=USER,
            password=PASSWORD,
            database="gym_db"
        )
        return conn
    except mysql.connector.Error as err:
        print("Error connecting to database:", err)
        return None


def create_database():
    """Create the database if it does not exist."""
    conn = mysql.connector.connect(
        host=HOST,
        user=USER,
        password=PASSWORD
    )
    cursor = conn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS gym_db")
    conn.close()


def create_tables():
    """Create all the tables."""
    conn = connect_to_database()
    if conn:
        cursor = conn.cursor()

        # Members table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS members (
                member_id VARCHAR(10) PRIMARY KEY,
                name VARCHAR(100),
                age INT,
                phone VARCHAR(15)
            )
        """)

        # Trainers table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS trainers (
                trainer_id VARCHAR(10) PRIMARY KEY,
                name VARCHAR(100),
                specialization VARCHAR(100),
                phone VARCHAR(15)
            )
        """)

        # Classes table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS classes (
                class_id VARCHAR(10) PRIMARY KEY,
                name VARCHAR(100),
                schedule VARCHAR(50),
                trainer_id VARCHAR(10),
                FOREIGN KEY (trainer_id) REFERENCES trainers(trainer_id)
                    ON DELETE SET NULL ON UPDATE CASCADE
            )
        """)

        # Memberships table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS memberships (
                membership_id INT AUTO_INCREMENT PRIMARY KEY,
                member_id VARCHAR(10),
                class_id VARCHAR(10),
                start_date DATE,
                end_date DATE,
                FOREIGN KEY (member_id) REFERENCES members(member_id)
                    ON DELETE CASCADE ON UPDATE CASCADE,
                FOREIGN KEY (class_id) REFERENCES classes(class_id)
                    ON DELETE CASCADE ON UPDATE CASCADE
            )
        """)

        conn.commit()
        conn.close()


def add_member():
    """Add a new member."""
    conn = connect_to_database()
    if conn:
        cursor = conn.cursor()
        member_id = input("Enter member ID: ")
        name = input("Enter member name: ")
        age = int(input("Enter member age: "))
        phone = input("Enter member phone number: ")
        query = "INSERT INTO members (member_id, name, age, phone) VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (member_id, name, age, phone))
        conn.commit()
        print("Member added successfully!")
        conn.close()


def add_trainer():
    """Add a new trainer."""
    conn = connect_to_database()
    if conn:
        cursor = conn.cursor()
        trainer_id = input("Enter trainer ID: ")
        name = input("Enter trainer name: ")
        specialization = input("Enter trainer specialization: ")
        phone = input("Enter trainer phone number: ")
        query = "INSERT INTO trainers (trainer_id, name, specialization, phone) VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (trainer_id, name, specialization, phone))
        conn.commit()
        print("Trainer added successfully!")
        conn.close()


def add_class():
    """Add a new class."""
    conn = connect_to_database()
    if conn:
        cursor = conn.cursor()
        class_id = input("Enter class ID: ")
        name = input("Enter class name: ")
        schedule = input("Enter class schedule (e.g., Mon-Wed-Fri 6 PM): ")
        trainer_id = input("Enter trainer ID (optional): ")
        query = "INSERT INTO classes (class_id, name, schedule, trainer_id) VALUES (%s, %s, %s, %s)"
        if trainer_id == "":
            trainer_id = None
        cursor.execute(query, (class_id, name, schedule, trainer_id))
        conn.commit()
        print("Class added successfully!")
        conn.close()


def add_membership():
    """Add a new membership."""
    conn = connect_to_database()
    if conn:
        cursor = conn.cursor()
        member_id = input("Enter member ID: ")
        class_id = input("Enter class ID: ")
        start_date = input("Enter start date (YYYY-MM-DD): ")
        end_date = input("Enter end date (YYYY-MM-DD): ")
        query = "INSERT INTO memberships (member_id, class_id, start_date, end_date) VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (member_id, class_id, start_date, end_date))
        conn.commit()
        print("Membership added successfully!")
        conn.close()


def view_members():
    """View all members."""
    conn = connect_to_database()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM members")
        results = cursor.fetchall()
        print("\nMembers:")
        for row in results:
            print("ID:", row[0], ", Name:", row[1], ", Age:", row[2], ", Phone:", row[3])
        conn.close()


def view_trainers():
    """View all trainers."""
    conn = connect_to_database()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM trainers")
        results = cursor.fetchall()
        print("\nTrainers:")
        for row in results:
            print("ID:", row[0], ", Name:", row[1], ", Specialization:", row[2], ", Phone:", row[3])
        conn.close()


def view_classes():
    """View all classes."""
    conn = connect_to_database()
    if conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT classes.class_id, classes.name, classes.schedule, trainers.name
            FROM classes
            LEFT JOIN trainers ON classes.trainer_id = trainers.trainer_id
        """)
        results = cursor.fetchall()
        print("\nClasses:")
        for row in results:
            print("ID:", row[0], ", Name:", row[1], ", Schedule:", row[2], ", Trainer:", row[3])
        conn.close()


def view_memberships():
    """View all memberships."""
    conn = connect_to_database()
    if conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT memberships.membership_id, members.name, classes.name,
                   memberships.start_date, memberships.end_date
            FROM memberships
            JOIN members ON memberships.member_id = members.member_id
            JOIN classes ON memberships.class_id = classes.class_id
        """)
        results = cursor.fetchall()
        print("\nMemberships:")
        for row in results:
            print("ID:", row[0], ", Member:", row[1], ", Class:", row[2],
                  ", Start Date:", row[3], ", End Date:", row[4])
        conn.close()


def main_menu():
    """Main menu."""
    while True:
        print("\n--- Gym Management System ---")
        print("1. Add Member")
        print("2. Add Trainer")
        print("3. Add Class")
        print("4. Add Membership")
        print("5. View Members")
        print("6. View Trainers")
        print("7. View Classes")
        print("8. View Memberships")
        print("9. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            add_member()
        elif choice == "2":
            add_trainer()
        elif choice == "3":
            add_class()
        elif choice == "4":
            add_membership()
        elif choice == "5":
            view_members()
        elif choice == "6":
            view_trainers()
        elif choice == "7":
            view_classes()
        elif choice == "8":
            view_memberships()
        elif choice == "9":
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


# Create database and tables, then run the program
create_database()
create_tables()

if __name__ == "__main__":
    main_menu()
