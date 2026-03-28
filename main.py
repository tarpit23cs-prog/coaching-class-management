import json
import os
from typing import Optional

class Student:
    def __init__(self, roll_no, name, class_name, session, total_fee=0, amount_paid=0, attendance=0):
        self.roll_no = roll_no
        self.name = name
        self.class_name = class_name
        self.session = session
        self.total_fee = total_fee
        self.amount_paid = amount_paid
        self.balance = total_fee - amount_paid
        self.attendance = attendance
        self.attendance_record = []
        self.next: Optional['Student'] = None


class CoachingClass:
    def __init__(self):
        self.head: Optional[Student] = None
        self.load_data()

    def add_student(self, roll_no, name, class_name, session, total_fee=0, amount_paid=0, attendance=0):
        new_student = Student(roll_no, name, class_name, session, total_fee, amount_paid, attendance)

        if not self.head:
            self.head = new_student
        else:
            current = self.head
            while current and current.next:
                current = current.next
            if current:
                current.next = new_student

        self.save_data()
        print(f"Student '{name}' added successfully!")

    def update_student(self, roll_no, new_name=None, new_class_name=None, new_session=None,
                       new_total_fee=None, new_amount_paid=None, new_attendance=None):

        current = self.head
        while current:
            if current.roll_no == roll_no:

                if new_name:
                    current.name = new_name
                if new_class_name:
                    current.class_name = new_class_name
                if new_session:
                    current.session = new_session
                if new_total_fee is not None:
                    current.total_fee = new_total_fee
                if new_amount_paid is not None:
                    current.amount_paid = new_amount_paid
                    current.balance = current.total_fee - current.amount_paid
                if new_attendance is not None:
                    current.attendance = new_attendance

                self.save_data()
                print(f"Student Roll No {roll_no} updated successfully!")
                return

            current = current.next

        print(f"Student Roll No {roll_no} not found.")

    def search_student(self, roll_no):
        current = self.head

        while current:
            if current.roll_no == roll_no:
                print("\n--- Student Details ---")
                print(f"Roll No: {current.roll_no}")
                print(f"Name: {current.name}")
                print(f"Class: {current.class_name}")
                print(f"Session: {current.session}")
                print(f"Total Fee: ₹{current.total_fee}")
                print(f"Amount Paid: ₹{current.amount_paid}")
                print(f"Balance: ₹{current.balance}")
                print(f"Attendance: {current.attendance}%")
                return

            current = current.next

        print(f"Student Roll No {roll_no} not found.")

    def display_all_students(self):
        if not self.head:
            print("\nNo student records available.")
            return

        print("\n--- All Students ---")
        current = self.head

        while current:
            print(f"\nRoll No: {current.roll_no}")
            print(f"Name: {current.name}")
            print(f"Class: {current.class_name}")
            print(f"Session: {current.session}")
            print(f"Total Fee: ₹{current.total_fee}")
            print(f"Amount Paid: ₹{current.amount_paid}")
            print(f"Balance: ₹{current.balance}")
            print(f"Attendance: {current.attendance}%")
            print("--------------------")
            current = current.next

    def show_fees_info(self):
        if not self.head:
            print("\nNo student records available.")
            return

        print("\n--- Fees Information ---")
        current = self.head

        while current:
            print(f"Roll No: {current.roll_no} | Total: ₹{current.total_fee} | Paid: ₹{current.amount_paid} | Balance: ₹{current.balance}")
            current = current.next

    def show_attendance_info(self):
        if not self.head:
            print("\nNo student records available.")
            return

        print("\n--- Attendance Information ---")
        current = self.head

        while current:
            print(f"Roll No: {current.roll_no} | Attendance: {current.attendance}%")
            current = current.next

    def mark_attendance(self):
        if not self.head:
            print("\nNo student records available.")
            return

        print("\n--- Mark Attendance ---")
        current = self.head

        while current:
            status = input(f"{current.name} (Roll No: {current.roll_no}) present? (p/a): ").strip().lower()

            if status == 'p':
                current.attendance_record.append('Present')
            else:
                current.attendance_record.append('Absent')

            current = current.next

        self.save_data()
        self.show_attendance_report()

    def show_attendance_report(self):
        choice = input("\nShow report (today/overall): ").strip().lower()

        if choice == 'today':
            self.display_daily_attendance()
        elif choice == 'overall':
            self.display_overall_attendance()
        else:
            print("Invalid choice.")

    def display_daily_attendance(self):
        print("\n--- Daily Attendance ---")
        current = self.head

        while current:
            status = current.attendance_record[-1] if current.attendance_record else "No record"
            print(f"{current.roll_no} - {current.name}: {status}")
            current = current.next

    def display_overall_attendance(self):
        print("\n--- Overall Attendance ---")
        current = self.head

        while current:
            present = current.attendance_record.count('Present')
            total = len(current.attendance_record)
            percent = (present / total * 100) if total > 0 else 0

            print(f"{current.roll_no} - {current.name}: {percent:.2f}%")
            current = current.next

    def save_data(self):
        students = []
        current = self.head

        while current:
            students.append({
                'roll_no': current.roll_no,
                'name': current.name,
                'class_name': current.class_name,
                'session': current.session,
                'total_fee': current.total_fee,
                'amount_paid': current.amount_paid,
                'attendance': current.attendance,
                'attendance_record': current.attendance_record
            })
            current = current.next

        with open('students.json', 'w') as file:
            json.dump(students, file, indent=4)

    def load_data(self):
        if not os.path.exists('students.json'):
            return

        with open('students.json', 'r') as file:
            students = json.load(file)

        for s in students:
            self.add_student(
                s['roll_no'],
                s['name'],
                s['class_name'],
                s['session'],
                s['total_fee'],
                s['amount_paid'],
                s['attendance']
            )

            current = self.head
            while current and current.next:
                current = current.next

            if current:
                current.attendance_record = s.get('attendance_record', [])


def print_menu():
    print("\n--- Coaching Class Management ---")
    print("1. Add Student")
    print("2. Update Student")
    print("3. Search Student")
    print("4. Display All Students")
    print("5. Show Fees Info")
    print("6. Show Attendance Info")
    print("7. Mark Attendance")
    print("8. Exit")


def main():
    system = CoachingClass()

    while True:
        print_menu()
        choice = input("Enter choice: ")

        if choice == '1':
            system.add_student(
                input("Roll No: "),
                input("Name: "),
                input("Class: "),
                input("Session: "),
                float(input("Total Fee: ")),
                float(input("Paid: ")),
                float(input("Attendance: "))
            )

        elif choice == '2':
            system.update_student(
                input("Roll No: "),
                input("New Name: ") or None,
                input("New Class: ") or None,
                input("New Session: ") or None,
                float(x) if (x := input("New Total Fee: ")) else None,
                float(x) if (x := input("New Paid: ")) else None,
                float(x) if (x := input("New Attendance: ")) else None
            )

        elif choice == '3':
            system.search_student(input("Roll No: "))

        elif choice == '4':
            system.display_all_students()

        elif choice == '5':
            system.show_fees_info()

        elif choice == '6':
            system.show_attendance_info()

        elif choice == '7':
            system.mark_attendance()

        elif choice == '8':
            print("Exiting...")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()