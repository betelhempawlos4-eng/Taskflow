# TaskFlow | Project Management Platform

**Organize projects. Manage tasks. Track progress. Stay productive.**

TaskFlow is a web-based project management application developed with Django. It provides users with a simple and organized workspace to create projects, manage tasks, monitor progress, and keep their work under control.

---

## Overview

Managing multiple projects and tasks can become difficult without proper organization. TaskFlow addresses this challenge by providing a centralized platform where users can organize their projects, break work into manageable tasks, and track completion.

The application includes user authentication, project management, task management, and progress tracking.

## Key Features

### User Authentication
- User registration and login.
- Secure password handling through Django authentication.
- Personalized user dashboards.

### Project Management
- Create new projects.
- Add project descriptions.
- View individual project details.
- Delete projects when they are no longer needed.

### Task Management
- Create tasks within projects.
- Edit task information.
- Delete tasks.
- Assign task priorities: Low, Medium, and High.
- Set task due dates.
- Track task status: To Do, In Progress, and Completed.

### Dashboard
- View personal projects.
- Access project details.
- Monitor task progress.
- Manage work from one central location.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web application framework |
| SQLite | Database |
| HTML5 | Page structure |
| CSS3 | Styling and layout |
| Font Awesome | Interface icons |

---

## Project Structure

```text
TaskFlow/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── tasks/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── templates/
│   ├── base.html
│   └── tasks/
│       ├── dashboard.html
│       ├── project_form.html
│       ├── project_detail.html
│       ├── task_form.html
│       ├── login.html
│       └── register.html
│
├── static/
│   └── css/
│       └── style.css
│
├── .gitignore
├── db.sqlite3
├── manage.py
├── README.md
└── requirements.txt
```

---

## Installation and Setup

Follow these steps to run TaskFlow locally.

### Prerequisites

- Python 3.10 or later
- Git
- A code editor such as Visual Studio Code

### 1. Clone the Repository

```bash
git clone https://github.com/betelhempawlos4-eng/Taskflow.git
```

### 2. Navigate to the Project Directory

```bash
cd Taskflow
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Start the Development Server

```bash
python manage.py runserver
```

### 8. Access the Application

Open your browser and visit:

`http://127.0.0.1:8000/`

---

## Application Workflow

1. Register a new account.
2. Log in to your personal dashboard.
3. Create a project.
4. Add tasks to the project.
5. Set task priorities and due dates.
6. Update task statuses as work progresses.
7. Monitor and manage your projects.

---

## Learning Objectives

This project demonstrates practical implementation of:

- Django application architecture.
- Model-View-Template (MVT) architecture.
- Database relationships and ORM operations.
- User authentication and authorization.
- Form handling and validation.
- CRUD operations.
- Frontend and backend integration.
- Git and GitHub version control.

---

## Future Improvements

Potential enhancements include:

- Project collaboration and team members.
- Task comments and attachments.
- Deadline notifications and reminders.
- Advanced search and filtering.
- Project progress analytics.
- REST API integration.

---

## Project Information

**Project:** TaskFlow – Project Management Tool  
**Developer:** Betelhem Pawlos Kefyalew  
**Framework:** Django  
**Database:** SQLite  
**Development:** CodeAlpha Internship Project

## Author

**Betelhem Pawlos Kefyalew**

- GitHub: [@betelhempawlos4-eng](https://github.com/betelhempawlos4-eng)

---

*Built to make project organization and task management simpler.*