# core/management/commands/seed_data.py
# Management command to create initial sample data
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.db import transaction
from accounts.models import Role
from employees.models import Employee
from students.models import Student
from courses.models import Course, Enrollment
from inventory.models import InventoryItem
from attendance.models import Attendance
import random
from datetime import date, timedelta

User = get_user_model()

class Command(BaseCommand):
    help = 'Seeds the database with sample data for demonstration.'

    @transaction.atomic
    def handle(self, *args, **options):
        self.stdout.write("Starting database seeding...")

        # 1. Create Roles
        self.stdout.write("Creating roles...")
        roles = {}
        for role_name in ['ADMIN', 'EMPLOYEE', 'STUDENT']:
            role, created = Role.objects.get_or_create(name=role_name)
            roles[role_name] = role
        self.stdout.write(self.style.SUCCESS("Roles created successfully."))

        # 2. Create an Admin User
        self.stdout.write("Creating admin user...")
        admin_user, created = User.objects.get_or_create(username='admin', defaults={
            'email': 'admin@edu.erp',
            'is_superuser': True,
            'is_staff': True,
            'role': roles['ADMIN']
        })
        admin_user.set_password('adminpassword')
        admin_user.save()
        self.stdout.write(self.style.SUCCESS("Admin user 'admin' with password 'adminpassword' created."))

        # 3. Create Employees
        self.stdout.write("Creating sample employees...")
        employees_data = [
            {'name': 'John Doe', 'email': 'john.doe@edu.erp', 'position': 'Head Teacher'},
            {'name': 'Jane Smith', 'email': 'jane.smith@edu.erp', 'position': 'IT Manager'},
            {'name': 'Peter Jones', 'email': 'peter.jones@edu.erp', 'position': 'Librarian'},
        ]
        employees = []
        for emp_data in employees_data:
            user, _ = User.objects.get_or_create(username=emp_data['email'].split('@')[0], defaults={
                'email': emp_data['email'],
                'role': roles['EMPLOYEE']
            })
            user.set_password('password123')
            user.save()
            employee, _ = Employee.objects.get_or_create(user=user, defaults=emp_data)
            employees.append(employee)
        self.stdout.write(self.style.SUCCESS(f"{len(employees)} employees created."))

        # 4. Create Students
        self.stdout.write("Creating sample students...")
        students_data = [
            {'name': 'Alice Johnson', 'email': 'alice.j@edu.erp', 'date_of_birth': date(2005, 5, 10)},
            {'name': 'Bob Williams', 'email': 'bob.w@edu.erp', 'date_of_birth': date(2004, 8, 20)},
            {'name': 'Charlie Brown', 'email': 'charlie.b@edu.erp', 'date_of_birth': date(2006, 2, 15)},
        ]
        students = []
        for stu_data in students_data:
            user, _ = User.objects.get_or_create(username=stu_data['email'].split('@')[0], defaults={
                'email': stu_data['email'],
                'role': roles['STUDENT']
            })
            user.set_password('password123')
            user.save()
            student, _ = Student.objects.get_or_create(user=user, defaults=stu_data)
            students.append(student)
        self.stdout.write(self.style.SUCCESS(f"{len(students)} students created."))

        # 5. Create Courses and Enrollments
        self.stdout.write("Creating sample courses and enrollments...")
        courses = []
        course_names = ['Mathematics 101', 'Computer Science 202', 'English Literature', 'History of Art']
        for name in course_names:
            teacher = random.choice(employees)
            course, _ = Course.objects.get_or_create(name=name, defaults={'teacher': teacher})
            courses.append(course)

        for student in students:
            for course in random.sample(courses, 2):  # Each student enrolls in 2 courses
                Enrollment.objects.get_or_create(student=student, course=course)
        self.stdout.write(self.style.SUCCESS(f"{len(courses)} courses and multiple enrollments created."))

        # 6. Create Inventory Items
        self.stdout.write("Creating sample inventory items...")
        inventory_items = [
            {'name': 'Projector', 'quantity': 5, 'category': 'Electronics'},
            {'name': 'Chalkboard Marker', 'quantity': 100, 'category': 'Supplies'},
            {'name': 'Desk', 'quantity': 50, 'category': 'Furniture'},
        ]
        for item_data in inventory_items:
            InventoryItem.objects.get_or_create(**item_data)
        self.stdout.write(self.style.SUCCESS(f"{len(inventory_items)} inventory items created."))

        # 7. Create some Attendance records
        self.stdout.write("Creating sample attendance records...")
        today = date.today()
        for i in range(1, 10):
            day = today - timedelta(days=i)
            for student in students:
                Attendance.objects.get_or_create(
                    student=student,
                    date=day,
                    defaults={'status': random.choice(['Present', 'Absent', 'Late'])}
                )
            for employee in employees:
                Attendance.objects.get_or_create(
                    employee=employee,
                    date=day,
                    defaults={'status': random.choice(['Present', 'Absent', 'Late'])}
                )
        self.stdout.write(self.style.SUCCESS("Attendance records created."))

        self.stdout.write(self.style.SUCCESS("Database seeding complete!"))