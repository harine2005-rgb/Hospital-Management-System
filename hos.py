from modules.doctor import (
    create_doctor_table,
    add_doctor,
    view_doctors,
    search_doctor,
    update_doctor,
    delete_doctor
)

from modules.patient import (
    create_patient_table,
    add_patient,
    view_patients,
    search_patient,
    update_patient,
    delete_patient
)

from modules.appointment import (
    create_appointment_table,
    book_appointment,
    view_appointments,
    search_appointment,
    update_appointment,
    cancel_appointment
)

from modules.dashboard import show_dashboard

from modules.reports import reports_menu


# =====================================
# INITIALIZE DATABASE TABLES
# =====================================

def initialize_database():

    print("\nInitializing Hospital Database...")

    create_doctor_table()

    create_patient_table()

    create_appointment_table()

    print("\nDatabase initialized successfully!")


# =====================================
# DOCTOR MANAGEMENT MENU
# =====================================

def doctor_menu():

    while True:

        print("\n========== DOCTOR MANAGEMENT ==========")

        print("1. Add Doctor")
        print("2. View Doctors")
        print("3. Search Doctor")
        print("4. Update Doctor")
        print("5. Delete Doctor")
        print("6. Back to Main Menu")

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

            break

        else:

            print("Invalid choice!")


# =====================================
# PATIENT MANAGEMENT MENU
# =====================================

def patient_menu():

    while True:

        print("\n========== PATIENT MANAGEMENT ==========")

        print("1. Add Patient")
        print("2. View Patients")
        print("3. Search Patient")
        print("4. Update Patient")
        print("5. Delete Patient")
        print("6. Back to Main Menu")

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

            break

        else:

            print("Invalid choice!")


# =====================================
# APPOINTMENT MANAGEMENT MENU
# =====================================

def appointment_menu():

    while True:

        print("\n========== APPOINTMENT MANAGEMENT ==========")

        print("1. Book Appointment")
        print("2. View Appointments")
        print("3. Search Appointment")
        print("4. Update Appointment")
        print("5. Cancel Appointment")
        print("6. Back to Main Menu")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            book_appointment()

        elif choice == "2":

            view_appointments()

        elif choice == "3":

            search_appointment()

        elif choice == "4":

            update_appointment()

        elif choice == "5":

            cancel_appointment()

        elif choice == "6":

            break

        else:

            print("Invalid choice!")


# =====================================
# MAIN APPLICATION
# =====================================

def main():

    initialize_database()

    while True:

        print("\n")
        print("=" * 45)
        print("       HOSPITAL MANAGEMENT SYSTEM")
        print("=" * 45)

        print("1. Hospital Dashboard")
        print("2. Doctor Management")
        print("3. Patient Management")
        print("4. Appointment Management")
        print("5. Hospital Reports")
        print("6. Exit")

        print("=" * 45)

        choice = input("\nEnter your choice: ")

        if choice == "1":

            show_dashboard()

        elif choice == "2":

            doctor_menu()

        elif choice == "3":

            patient_menu()

        elif choice == "4":

            appointment_menu()

        elif choice == "5":

            reports_menu()

        elif choice == "6":

            print("\nThank you for using Hospital Management System!")

            print("Application closed successfully.")

            break

        else:

            print("\nInvalid choice! Please try again.")


# =====================================
# PROGRAM EXECUTION
# =====================================

if __name__ == "__main__":

    main()