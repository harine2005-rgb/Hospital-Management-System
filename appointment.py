from database.db_connection import get_connection
from datetime import datetime
import re


# =====================================
# INPUT VALIDATION FUNCTIONS
# =====================================

def get_valid_id(message):

    while True:
        try:
            value = int(input(message))

            if value > 0:
                return value

            print("ID must be greater than zero!")

        except ValueError:
            print("Please enter a valid numeric ID!")


def get_valid_date(message):

    while True:
        date = input(message).strip()

        try:
            datetime.strptime(date, "%Y-%m-%d")
            return date

        except ValueError:
            print("Invalid date! Use YYYY-MM-DD format.")


def get_valid_time(message):

    while True:
        time = input(message).strip()

        if re.fullmatch(r"(?:[01]\d|2[0-3]):[0-5]\d", time):
            return time

        print("Invalid time! Use HH:MM format (24-hour clock).")


def get_valid_reason(message):

    while True:
        reason = input(message).strip()

        if reason:
            return reason

        print("Appointment reason cannot be empty!")


# =====================================
# CHECK APPOINTMENT CONFLICT
# =====================================

def check_appointment_conflict(
    cursor,
    doctor_id,
    patient_id,
    appointment_date,
    appointment_time,
    exclude_id=None
):

    query = """
        SELECT appointment_id
        FROM appointments
        WHERE appointment_date = ?
        AND appointment_time = ?
        AND status != 'Cancelled'
        AND (
            doctor_id = ?
            OR patient_id = ?
        )
    """

    values = [
        appointment_date,
        appointment_time,
        doctor_id,
        patient_id
    ]

    if exclude_id is not None:
        query += " AND appointment_id != ?"
        values.append(exclude_id)

    cursor.execute(query, values)

    return cursor.fetchone()


# =====================================
# CREATE APPOINTMENT TABLE
# =====================================

def create_appointment_table():

    connection = get_connection()

    if connection:
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS appointments (
                appointment_id INTEGER PRIMARY KEY AUTOINCREMENT,
                doctor_id INTEGER NOT NULL,
                patient_id INTEGER NOT NULL,
                appointment_date TEXT NOT NULL,
                appointment_time TEXT NOT NULL,
                reason TEXT,
                status TEXT DEFAULT 'Scheduled',
                FOREIGN KEY (doctor_id)
                REFERENCES doctors(doctor_id),
                FOREIGN KEY (patient_id)
                REFERENCES patients(patient_id)
            )
        """)

        connection.commit()
        connection.close()

        print("Appointment table created successfully!")


# =====================================
# BOOK APPOINTMENT
# =====================================

def book_appointment():

    print("\n========== BOOK APPOINTMENT ==========")

    doctor_id = get_valid_id("Enter Doctor ID: ")
    patient_id = get_valid_id("Enter Patient ID: ")

    appointment_date = get_valid_date(
        "Enter appointment date (YYYY-MM-DD): "
    )

    appointment_time = get_valid_time(
        "Enter appointment time (HH:MM): "
    )

    reason = get_valid_reason("Enter appointment reason: ")

    connection = get_connection()

    if connection:
        try:
            cursor = connection.cursor()

            # Check doctor
            cursor.execute("""
                SELECT doctor_id FROM doctors
                WHERE doctor_id = ?
            """, (doctor_id,))

            doctor = cursor.fetchone()

            if not doctor:
                print("Doctor ID not found.")
                return

            # Check patient
            cursor.execute("""
                SELECT patient_id FROM patients
                WHERE patient_id = ?
            """, (patient_id,))

            patient = cursor.fetchone()

            if not patient:
                print("Patient ID not found.")
                return

            # Check appointment conflict
            conflict = check_appointment_conflict(
                cursor,
                doctor_id,
                patient_id,
                appointment_date,
                appointment_time
            )

            if conflict:
                print("Appointment conflict!")
                print(
                    "The doctor or patient already has "
                    "an appointment at this date and time."
                )
                return

            # Insert appointment
            cursor.execute("""
                INSERT INTO appointments (
                    doctor_id,
                    patient_id,
                    appointment_date,
                    appointment_time,
                    reason
                )
                VALUES (?, ?, ?, ?, ?)
            """, (
                doctor_id,
                patient_id,
                appointment_date,
                appointment_time,
                reason
            ))

            connection.commit()

            print("\nAppointment booked successfully!")

        except Exception as e:
            print("Error:", e)

        finally:
            connection.close()


# =====================================
# VIEW APPOINTMENTS
# =====================================

def view_appointments():

    print("\n========== APPOINTMENT LIST ==========")

    connection = get_connection()

    if connection:
        cursor = connection.cursor()

        cursor.execute("""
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
            ORDER BY appointments.appointment_id
        """)

        appointments = cursor.fetchall()

        if appointments:
            for appointment in appointments:
                print("\nAppointment ID:", appointment["appointment_id"])
                print("Doctor:", appointment["doctor_name"])
                print("Patient:", appointment["patient_name"])
                print("Date:", appointment["appointment_date"])
                print("Time:", appointment["appointment_time"])
                print("Reason:", appointment["reason"])
                print("Status:", appointment["status"])

        else:
            print("No appointments found.")

        connection.close()


# =====================================
# SEARCH APPOINTMENT
# =====================================

def search_appointment():

    appointment_id = get_valid_id("\nEnter Appointment ID: ")

    connection = get_connection()

    if connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT * FROM appointments
            WHERE appointment_id = ?
        """, (appointment_id,))

        appointment = cursor.fetchone()

        if appointment:
            print("\nAppointment Found!")
            print("Appointment ID:", appointment["appointment_id"])
            print("Doctor ID:", appointment["doctor_id"])
            print("Patient ID:", appointment["patient_id"])
            print("Date:", appointment["appointment_date"])
            print("Time:", appointment["appointment_time"])
            print("Reason:", appointment["reason"])
            print("Status:", appointment["status"])

        else:
            print("Appointment not found.")

        connection.close()


# =====================================
# UPDATE APPOINTMENT
# =====================================

def update_appointment():

    appointment_id = get_valid_id("\nEnter Appointment ID: ")

    connection = get_connection()

    if connection:
        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT * FROM appointments
                WHERE appointment_id = ?
            """, (appointment_id,))

            appointment = cursor.fetchone()

            if appointment:

                if appointment["status"] == "Cancelled":
                    print("Cancelled appointments cannot be updated.")
                    return

                appointment_date = get_valid_date(
                    "Enter new date (YYYY-MM-DD): "
                )

                appointment_time = get_valid_time(
                    "Enter new time (HH:MM): "
                )

                reason = get_valid_reason("Enter new reason: ")

                conflict = check_appointment_conflict(
                    cursor,
                    appointment["doctor_id"],
                    appointment["patient_id"],
                    appointment_date,
                    appointment_time,
                    appointment_id
                )

                if conflict:
                    print("Appointment conflict!")
                    print("The doctor or patient is already booked.")
                    return

                cursor.execute("""
                    UPDATE appointments
                    SET appointment_date = ?,
                        appointment_time = ?,
                        reason = ?
                    WHERE appointment_id = ?
                """, (
                    appointment_date,
                    appointment_time,
                    reason,
                    appointment_id
                ))

                connection.commit()

                print("\nAppointment updated successfully!")

            else:
                print("Appointment not found.")

        except Exception as e:
            print("Error:", e)

        finally:
            connection.close()


# =====================================
# CANCEL APPOINTMENT
# =====================================

def cancel_appointment():

    appointment_id = get_valid_id("\nEnter Appointment ID: ")

    connection = get_connection()

    if connection:
        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT * FROM appointments
                WHERE appointment_id = ?
            """, (appointment_id,))

            appointment = cursor.fetchone()

            if appointment:

                if appointment["status"] == "Cancelled":
                    print("This appointment is already cancelled.")
                    return

                confirm = input(
                    "Cancel this appointment? (yes/no): "
                ).strip().lower()

                if confirm == "yes":

                    cursor.execute("""
                        UPDATE appointments
                        SET status = 'Cancelled'
                        WHERE appointment_id = ?
                    """, (appointment_id,))

                    connection.commit()

                    print("\nAppointment cancelled successfully!")

                else:
                    print("Cancellation stopped.")

            else:
                print("Appointment not found.")

        except Exception as e:
            print("Error:", e)

        finally:
            connection.close()


# =====================================
# TEST APPOINTMENT MODULE
# =====================================

if __name__ == "__main__":

    create_appointment_table()

    while True:

        print("\n========== APPOINTMENT MANAGEMENT ==========")
        print("1. Book Appointment")
        print("2. View Appointments")
        print("3. Search Appointment")
        print("4. Update Appointment")
        print("5. Cancel Appointment")
        print("6. Exit")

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
            print("Exiting Appointment Management.")
            break

        else:
            print("Invalid choice. Try again.")