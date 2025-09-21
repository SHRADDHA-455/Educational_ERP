# tests/test_api.py
# Unit tests for core API endpoints
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth import get_user_model
from accounts.models import Role
from employees.models import Employee
from students.models import Student
from courses.models import Course
from inventory.models import InventoryItem

User = get_user_model()

class APITests(APITestCase):

    def setUp(self):
        # Create roles
        self.admin_role, _ = Role.objects.get_or_create(name='ADMIN')
        self.employee_role, _ = Role.objects.get_or_create(name='EMPLOYEE')
        
        # Create a user with admin role to perform authenticated requests
        self.admin_user = User.objects.create_user(
            username='test_admin',
            email='test_admin@example.com',
            password='testpassword',
            role=self.admin_role,
        )
        # Create a sample employee
        self.employee = Employee.objects.create(
            user=self.admin_user,
            name='Test Employee',
            email='test.employee@example.com',
            position='Test Position'
        )

        # Get JWT token
        token_url = reverse('token_obtain_pair')
        response = self.client.post(token_url, {'username': 'test_admin', 'password': 'testpassword'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.token = response.data['access']
        self.client.credentials(HTTP_AUTHORIZATION='Bearer ' + self.token)

    def test_dashboard_stats_endpoint(self):
        """
        Ensure the dashboard stats endpoint returns correct counts.
        """
        # Create some test data
        Student.objects.create(
            user=User.objects.create(username='student1', email='student1@test.com'),
            name='Student 1', 
            date_of_birth='2000-01-01'
        )
        Course.objects.create(
            name='Test Course',
            teacher=self.employee
        )
        InventoryItem.objects.create(name='Test Item', quantity=10)

        url = reverse('dashboard-stats')
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['employee_count'], 1)
        self.assertEqual(response.data['student_count'], 1)
        self.assertEqual(response.data['course_count'], 1)
        self.assertEqual(response.data['inventory_count'], 1)

    def test_employee_list_view_authenticated(self):
        """
        Ensure employee list view is accessible with authentication.
        """
        url = reverse('employee-list-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)

    def test_employee_list_view_unauthenticated(self):
        """
        Ensure employee list view is not accessible without authentication.
        """
        self.client.credentials() # Clear credentials
        url = reverse('employee-list-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)