from database.db_connection import get_connection
from datetime import date


# =====================================
# HOSPITAL DASHBOARD
# =====================================

def show_dashboard():

    connection = get_connection()

    if connection is None:
        print("Database connection failed!")
        return

    try:

        cursor = connection.cursor()

        # Total Doctors
        cursor.execute("SELECT COUNT(*) FROM doctors")
        total_doctors = cursor.fetchone()[0]

        # Total Patients
        cursor.execute("SELECT COUNT(*) FROM patients")
        total_patients = cursor.fetchone()[0]

        # Total Appointments
        cursor.execute("SELECT COUNT(*) FROM appointments")
        total_appointments = cursor.fetchone()[0]

        # Scheduled Appointments
        cursor.execute("""
            SELECT COUNT(*)
            FROM appointments
            WHERE status = 'Scheduled'
        """)
        scheduled_appointments = cursor.fetchone()[0]

        # Cancelled Appointments
        cursor.execute("""
            SELECT COUNT(*)
            FROM appointments
            WHERE status = 'Cancelled'
        """)
        cancelled_appointments = cursor.fetchone()[0]

        # Today's Appointments
        today = date.today().strftime("%Y-%m-%d")

        cursor.execute("""
            SELECT COUNT(*)
            FROM appointments
            WHERE appointment_date = ?
        """, (today,))

        today_appointments = cursor.fetchone()[0]

        # Display Dashboard
        print("\n")
        print("=" * 50)
        print("              HOSPITAL DASHBOARD")
        print("=" * 50)

        print(f"\nTotal Doctors          : {total_doctors}")
        print(f"Total Patients         : {total_patients}")
        print(f"Total Appointments     : {total_appointments}")

        print("-" * 50)

        print(f"Scheduled Appointments : {scheduled_appointments}")
        print(f"Cancelled Appointments : {cancelled_appointments}")
        print(f"Today's Appointments   : {today_appointments}")

        print("=" * 50)

    except Exception as e:

        print("Dashboard error:", e)

    finally:

        connection.close()


# =====================================
# RUN DASHBOARD
# =====================================

if __name__ == "__main__":

    show_dashboard()