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


def get_valid_age(message):

    while True:
        try:
            age = int(input(message))

            if 1 <= age <= 120:
                return age

            print("Age must be between 1 and 120!")

        except ValueError:
            print("Please enter a valid number!")


def get_valid_gender(message):

    while True:
        gender = input(message).strip().capitalize()

        if gender in ["Male", "Female", "Other"]:
            return gender

        print("Gender must be Male, Female, or Other!")


def get_valid_phone(message):

    while True:
        phone = input(message).strip()

        if re.fullmatch(r"[0-9]{10}", phone):
            return phone

        print("Phone number must contain exactly 10 digits!")


def get_valid_address(message):

    while True:
        address = input(message).strip()

        if address:
            return address

        print("Address cannot be empty!")


def get_valid_id(message):

    while True:
        try:
            patient_id = int(input(message))

            if patient_id > 0:
                return patient_id

            print("Patient ID must be greater than zero!")

        except ValueError:
            print("Please enter a valid numeric ID!")


# =====================================
# CREATE PATIENT TABLE
# =====================================

def create_patient_table():

    connection = get_connection()

    if connection:

        try:
            cursor = connection.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS patients (
                    patient_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    age INTEGER NOT NULL,
                    gender TEXT NOT NULL,
                    phone TEXT NOT NULL,
                    address TEXT NOT NULL
                )
            """)

            connection.commit()

            print("Patient table created successfully!")

        except Exception as e:
            print("Error:", e)

        finally:
            connection.close()


# =====================================
# ADD PATIENT
# =====================================

def add_patient():

    print("\n========== ADD PATIENT ==========")

    name = get_valid_name("Enter patient name: ")
    age = get_valid_age("Enter patient age: ")
    gender = get_valid_gender("Enter gender: ")
    phone = get_valid_phone("Enter phone number: ")
    address = get_valid_address("Enter address: ")

    connection = get_connection()

    if connection:

        try:
            cursor = connection.cursor()

            cursor.execute("""
                INSERT INTO patients
                (name, age, gender, phone, address)
                VALUES (?, ?, ?, ?, ?)
            """, (name, age, gender, phone, address))

            connection.commit()

            print("\nPatient added successfully!")

        except Exception as e:
            print("Error:", e)

        finally:
            connection.close()


# =====================================
# VIEW PATIENTS
# =====================================

def view_patients():

    print("\n========== PATIENT LIST ==========")

    connection = get_connection()

    if connection:

        try:
            cursor = connection.cursor()

            cursor.execute("SELECT * FROM patients")

            patients = cursor.fetchall()

            if patients:

                for patient in patients:

                    print("\nPatient ID:", patient["patient_id"])
                    print("Name:", patient["name"])
                    print("Age:", patient["age"])
                    print("Gender:", patient["gender"])
                    print("Phone:", patient["phone"])
                    print("Address:", patient["address"])

            else:
                print("No patients found.")

        except Exception as e:
            print("Error:", e)

        finally:
            connection.close()


# =====================================
# SEARCH PATIENT
# =====================================

def search_patient():

    patient_id = get_valid_id("\nEnter Patient ID: ")

    connection = get_connection()

    if connection:

        try:
            cursor = connection.cursor()

            cursor.execute(
                "SELECT * FROM patients WHERE patient_id = ?",
                (patient_id,)
            )

            patient = cursor.fetchone()

            if patient:

                print("\nPatient Found!")

                print("Patient ID:", patient["patient_id"])
                print("Name:", patient["name"])
                print("Age:", patient["age"])
                print("Gender:", patient["gender"])
                print("Phone:", patient["phone"])
                print("Address:", patient["address"])

            else:
                print("Patient not found.")

        except Exception as e:
            print("Error:", e)

        finally:
            connection.close()


# =====================================
# UPDATE PATIENT
# =====================================

def update_patient():

    patient_id = get_valid_id("\nEnter Patient ID to update: ")

    connection = get_connection()

    if connection:

        try:
            cursor = connection.cursor()

            cursor.execute(
                "SELECT * FROM patients WHERE patient_id = ?",
                (patient_id,)
            )

            patient = cursor.fetchone()

            if patient:

                name = get_valid_name("Enter new name: ")
                age = get_valid_age("Enter new age: ")
                gender = get_valid_gender("Enter new gender: ")
                phone = get_valid_phone("Enter new phone: ")
                address = get_valid_address("Enter new address: ")

                cursor.execute("""
                    UPDATE patients
                    SET name = ?,
                        age = ?,
                        gender = ?,
                        phone = ?,
                        address = ?
                    WHERE patient_id = ?
                """, (name, age, gender, phone, address, patient_id))

                connection.commit()

                print("\nPatient updated successfully!")

            else:
                print("Patient not found.")

        except Exception as e:
            print("Error:", e)

        finally:
            connection.close()


# =====================================
# DELETE PATIENT
# =====================================

def delete_patient():

    patient_id = get_valid_id("\nEnter Patient ID to delete: ")

    connection = get_connection()

    if connection:

        try:
            cursor = connection.cursor()

            # Check whether patient exists
            cursor.execute("""
                SELECT * FROM patients
                WHERE patient_id = ?
            """, (patient_id,))

            patient = cursor.fetchone()

            if not patient:

                print("Patient not found.")
                return

            # Check existing appointments
            cursor.execute("""
                SELECT COUNT(*) AS total
                FROM appointments
                WHERE patient_id = ?
            """, (patient_id,))

            result = cursor.fetchone()

            if result["total"] > 0:

                print("\nCannot delete this patient!")
                print("This patient has existing appointments.")

                return

            confirm = input(
                "Are you sure you want to delete this patient? (yes/no): "
            ).strip().lower()

            if confirm == "yes":

                cursor.execute("""
                    DELETE FROM patients
                    WHERE patient_id = ?
                """, (patient_id,))

                connection.commit()

                print("\nPatient deleted successfully!")

            else:
                print("Delete cancelled.")

        except Exception as e:
            print("Error deleting patient:", e)

        finally:
            connection.close()


# =====================================
# TEST PATIENT MODULE
# =====================================

if __name__ == "__main__":

    create_patient_table()

    while True:

        print("\n========== PATIENT MANAGEMENT ==========")

        print("1. Add Patient")
        print("2. View Patients")
        print("3. Search Patient")
        print("4. Update Patient")
        print("5. Delete Patient")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            add_patient()

        elif choice == "2":

            view_patients()

        elif choice == "3":

            search_patient()

        elif choice == "4":

            update_patient()

        elif choice == "5":

            delete_patient()

        elif choice == "6":

            print("Exiting Patient Management.")
            break

        else:

            print("Invalid choice. Try again.")