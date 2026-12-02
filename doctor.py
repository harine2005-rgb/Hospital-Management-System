from database.db_connection import get_connection
import re


# =====================================
# INPUT VALIDATION FUNCTIONS
# =====================================

def get_valid_name(message):

    while True:
        name = input(message).strip()

        if re.fullmatch(r"[A-Za-z ]+", name):
            return name

        print("Name must contain only letters and spaces!")


def get_valid_phone(message):

    while True:
        phone = input(message).strip()

        if re.fullmatch(r"[0-9]{10}", phone):
            return phone

        print("Phone number must contain exactly 10 digits!")


def get_valid_email(message):

    while True:
        email = input(message).strip()

        if re.fullmatch(r"[\w.-]+@[\w.-]+\.[A-Za-z]{2,}", email):
            return email

        print("Please enter a valid email address!")


def get_valid_id(message):

    while True:
        try:
            doctor_id = int(input(message))

            if doctor_id > 0:
                return doctor_id

            print("Doctor ID must be greater than zero!")

        except ValueError:
            print("Please enter a valid numeric ID!")


# =====================================
# CREATE DOCTOR TABLE
# =====================================

def create_doctor_table():

    connection = get_connection()

    if connection:

        try:
            cursor = connection.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS doctors (

                    doctor_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    specialization TEXT NOT NULL,
                    phone TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL

                )
            """)

            connection.commit()

            print("Doctor table created successfully!")

        except Exception as e:
            print("Error:", e)

        finally:
            connection.close()


# =====================================
# ADD DOCTOR
# =====================================

def add_doctor():

    print("\n========== ADD DOCTOR ==========")

    name = get_valid_name("Enter doctor name: ")

    specialization = get_valid_name("Enter specialization: ")

    phone = get_valid_phone("Enter phone number: ")

    email = get_valid_email("Enter email: ")

    connection = get_connection()

    if connection:

        try:
            cursor = connection.cursor()

            cursor.execute("""
                INSERT INTO doctors
                (name, specialization, phone, email)
                VALUES (?, ?, ?, ?)
            """, (name, specialization, phone, email))

            connection.commit()

            print("\nDoctor added successfully!")

        except Exception as e:
            print("Error adding doctor:", e)

        finally:
            connection.close()


# =====================================
# VIEW DOCTORS
# =====================================

def view_doctors():

    print("\n========== DOCTOR LIST ==========")

    connection = get_connection()

    if connection:

        try:
            cursor = connection.cursor()

            cursor.execute("SELECT * FROM doctors")

            doctors = cursor.fetchall()

            if doctors:

                for doctor in doctors:

                    print("\nDoctor ID:", doctor["doctor_id"])
                    print("Name:", doctor["name"])
                    print("Specialization:", doctor["specialization"])
                    print("Phone:", doctor["phone"])
                    print("Email:", doctor["email"])

            else:
                print("No doctors found.")

        except Exception as e:
            print("Error:", e)

        finally:
            connection.close()


# =====================================
# SEARCH DOCTOR
# =====================================

def search_doctor():

    doctor_id = get_valid_id("\nEnter Doctor ID: ")

    connection = get_connection()

    if connection:

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT * FROM doctors
                WHERE doctor_id = ?
            """, (doctor_id,))

            doctor = cursor.fetchone()

            if doctor:

                print("\nDoctor Found!")

                print("Doctor ID:", doctor["doctor_id"])
                print("Name:", doctor["name"])
                print("Specialization:", doctor["specialization"])
                print("Phone:", doctor["phone"])
                print("Email:", doctor["email"])

            else:
                print("Doctor not found.")

        except Exception as e:
            print("Error:", e)

        finally:
            connection.close()


# =====================================
# UPDATE DOCTOR
# =====================================

def update_doctor():

    doctor_id = get_valid_id("\nEnter Doctor ID to update: ")

    connection = get_connection()

    if connection:

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT * FROM doctors
                WHERE doctor_id = ?
            """, (doctor_id,))

            doctor = cursor.fetchone()

            if doctor:

                name = get_valid_name("Enter new doctor name: ")

                specialization = get_valid_name(
                    "Enter new specialization: "
                )

                phone = get_valid_phone("Enter new phone number: ")

                email = get_valid_email("Enter new email: ")

                cursor.execute("""
                    UPDATE doctors

                    SET name = ?,
                        specialization = ?,
                        phone = ?,
                        email = ?

                    WHERE doctor_id = ?

                """, (
                    name,
                    specialization,
                    phone,
                    email,
                    doctor_id
                ))

                connection.commit()

                print("\nDoctor updated successfully!")

            else:
                print("Doctor not found.")

        except Exception as e:
            print("Error updating doctor:", e)

        finally:
            connection.close()


# =====================================
# DELETE DOCTOR
# =====================================

def delete_doctor():

    doctor_id = get_valid_id("\nEnter Doctor ID to delete: ")

    connection = get_connection()

    if connection:

        try:
            cursor = connection.cursor()

            # Check whether doctor exists
            cursor.execute("""
                SELECT * FROM doctors
                WHERE doctor_id = ?
            """, (doctor_id,))

            doctor = cursor.fetchone()

            if not doctor:
                print("Doctor not found.")
                return

            # Check existing appointments
            cursor.execute("""
                SELECT COUNT(*) AS total
                FROM appointments
                WHERE doctor_id = ?
            """, (doctor_id,))

            result = cursor.fetchone()

            if result["total"] > 0:

                print("\nCannot delete this doctor!")
                print("This doctor has existing appointments.")

                return

            confirm = input(
                "Are you sure you want to delete this doctor? (yes/no): "
            ).strip().lower()

            if confirm == "yes":

                cursor.execute("""
                    DELETE FROM doctors
                    WHERE doctor_id = ?
                """, (doctor_id,))

                connection.commit()

                print("\nDoctor deleted successfully!")

            else:
                print("Delete cancelled.")

        except Exception as e:
            print("Error deleting doctor:", e)

        finally:
            connection.close()


# =====================================
# TEST DOCTOR MODULE
# =====================================

if __name__ == "__main__":

    create_doctor_table()

    while True:

        print("\n========== DOCTOR MANAGEMENT ==========")

        print("1. Add Doctor")
        print("2. View Doctors")
        print("3. Search Doctor")
        print("4. Update Doctor")
        print("5. Delete Doctor")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            add_doctor()

        elif choice == "2":

            view_doctors()

        elif choice == "3":

            search_doctor()

        elif choice == "4":

            update_doctor()

        elif choice == "5":

            delete_doctor()

        elif choice == "6":

            print("Exiting Doctor Management.")
            break

        else:

            print("Invalid choice. Try again.")