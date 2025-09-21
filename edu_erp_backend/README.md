# Educational ERP Backend (Django)

This is the backend for the `edu_erp` project, built with Django, Django REST Framework, and PostgreSQL.

## Features

- **User Accounts**: JWT authentication, roles (e.g., Student, Employee).
- **CRUD APIs**: For Employees, Students, Courses, and Inventory.
- **Attendance Tracking**: A simple model for recording student and employee attendance.
- **AI Integration**: A sample endpoint for basic attendance analytics and a scaffold for integrating with an LLM.
- **API Documentation**: Using DRF Spectacular for OpenAPI schema and Swagger UI.
- **Docker**: Containerized setup for easy local development.

## Setup & Installation

Follow the steps in the project's main README or the provided instructions to get the backend running locally.

## API Endpoints

- `/api/v1/auth/`: JWT token endpoints.
- `/api/v1/students/`: Student management.
- `/api/v1/employees/`: Employee management.
- `/api/v1/courses/`: Course management.
- `/api/v1/attendance/`: Attendance tracking.
- `/api/v1/inventory/`: Inventory management.
- `/api/v1/ai/`: AI-powered tools and analytics.

## Running Tests

```bash
python manage.py test