from database.db_connection import get_connection
from datetime import date, datetime


# =====================================
# COMMON APPOINTMENT QUERY
# =====================================

BASE_QUERY = """
    SELECT
        appointments.appointment_id,
        doctors.name AS doctor_name,
        patients.name AS patient_name,
        appointments.appointment_date,
        appointments.appointment_time,
        appointments.reason,
        appointments.status

    FROM appointments

    JOIN doctors
    ON appointments.doctor_id = doctors.doctor_id

    JOIN patients
    ON appointments.patient_id = patients.patient_id

    {condition}

    ORDER BY appointments.appointment_date,
             appointments.appointment_time
"""


# =====================================
# DISPLAY APPOINTMENT REPORT
# =====================================

def display_report(query, parameters=()):

    connection = get_connection()

    if connection is None:
        print("Database connection failed!")
        return

    try:

        cursor = connection.cursor()

        cursor.execute(query, parameters)

        appointments = cursor.fetchall()

        if not appointments:

            print("\nNo appointments found!")
            return

        print("\n" + "=" * 70)
        print("                  APPOINTMENT REPORT")
        print("=" * 70)

        for appointment in appointments:

            print(f"\nAppointment ID : {appointment['appointment_id']}")
            print(f"Doctor         : {appointment['doctor_name']}")
            print(f"Patient        : {appointment['patient_name']}")
            print(f"Date           : {appointment['appointment_date']}")
            print(f"Time           : {appointment['appointment_time']}")
            print(f"Reason         : {appointment['reason']}")
            print(f"Status         : {appointment['status']}")

            print("-" * 70)

    except Exception as e:

        print("Report error:", e)

    finally:

        connection.close()


# =====================================
# CHECK DOCTOR EXISTS
# =====================================

def doctor_exists(doctor_id):

    connection = get_connection()

    if connection is None:
        return False

    try:

        cursor = connection.cursor()

        cursor.execute(
            "SELECT doctor_id FROM doctors WHERE doctor_id = ?",
            (doctor_id,)
        )

        return cursor.fetchone() is not None

    finally:

        connection.close()


# =====================================
# CHECK PATIENT EXISTS
# =====================================

def patient_exists(patient_id):

    connection = get_connection()

    if connection is None:
        return False

    try:

        cursor = connection.cursor()

        cursor.execute(
            "SELECT patient_id FROM patients WHERE patient_id = ?",
            (patient_id,)
        )

        return cursor.fetchone() is not None

    finally:

        connection.close()


# =====================================
# 1. ALL APPOINTMENTS REPORT
# =====================================

def all_appointments_report():

    print("\n========== ALL APPOINTMENTS REPORT ==========")

    query = BASE_QUERY.format(condition="")

    display_report(query)


# =====================================
# 2. TODAY'S APPOINTMENTS REPORT
# =====================================

def todays_appointments_report():

    print("\n========== TODAY'S APPOINTMENTS REPORT ==========")

    today = date.today().strftime("%Y-%m-%d")

    query = BASE_QUERY.format(
        condition="WHERE appointments.appointment_date = ?"
    )

    display_report(query, (today,))


# =====================================
# 3. APPOINTMENTS BY DATE
# =====================================

def appointments_by_date_report():

    print("\n========== APPOINTMENTS BY DATE ==========")

    while True:

        appointment_date = input(
            "Enter date (YYYY-MM-DD): "
        ).strip()

        try:

            datetime.strptime(appointment_date, "%Y-%m-%d")
            break

        except ValueError:

            print("Invalid date! Please use YYYY-MM-DD.")


    query = BASE_QUERY.format(
        condition="WHERE appointments.appointment_date = ?"
    )

    display_report(query, (appointment_date,))


# =====================================
# 4. DOCTOR-WISE APPOINTMENT REPORT
# =====================================

def doctor_wise_report():

    print("\n========== DOCTOR-WISE APPOINTMENT REPORT ==========")

    try:

        doctor_id = int(input("Enter Doctor ID: "))

        if doctor_id <= 0:

            print("Doctor ID must be positive!")
            return

    except ValueError:

        print("Please enter a valid Doctor ID!")
        return

    if not doctor_exists(doctor_id):

        print("\nDoctor ID does not exist!")
        return

    query = BASE_QUERY.format(
        condition="WHERE appointments.doctor_id = ?"
    )

    display_report(query, (doctor_id,))


# =====================================
# 5. PATIENT-WISE APPOINTMENT REPORT
# =====================================

def patient_wise_report():

    print("\n========== PATIENT-WISE APPOINTMENT REPORT ==========")

    try:

        patient_id = int(input("Enter Patient ID: "))

        if patient_id <= 0:

            print("Patient ID must be positive!")
            return

    except ValueError:

        print("Please enter a valid Patient ID!")
        return

    if not patient_exists(patient_id):

        print("\nPatient ID does not exist!")
        return

    query = BASE_QUERY.format(
        condition="WHERE appointments.patient_id = ?"
    )

    display_report(query, (patient_id,))


# =====================================
# REPORTS MENU
# =====================================

def reports_menu():

    while True:

        print("\n")
        print("=" * 45)
        print("          HOSPITAL REPORTS")
        print("=" * 45)

        print("1. All Appointments Report")
        print("2. Today's Appointments Report")
        print("3. Appointments by Date")
        print("4. Doctor-Wise Report")
        print("5. Patient-Wise Report")
        print("6. Back to Main Menu")

        print("=" * 45)

        choice = input("\nEnter your choice: ")

        if choice == "1":

            all_appointments_report()

        elif choice == "2":

            todays_appointments_report()

        elif choice == "3":

            appointments_by_date_report()

        elif choice == "4":

            doctor_wise_report()

        elif choice == "5":

            patient_wise_report()

        elif choice == "6":

            break

        else:

            print("Invalid choice! Please try again.")


# =====================================
# RUN REPORTS MODULE
# =====================================

if __name__ == "__main__":

    reports_menu()