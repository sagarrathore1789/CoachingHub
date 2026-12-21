# CoachingHub – Coaching Institute Directory & Management System

CoachingHub is a Django-based web application that helps students discover coaching institutes, explore available courses, compare course fees, and find institute branch locations.

The platform also provides an administrative interface to manage institute information, courses, branches, contacts, and location details.

## Features

- **Institute Directory:** Browse coaching institutes and their details.
- **Search:** Search institutes by name and related information.
- **Filters:** Filter institutes by city, state, category, course, and fee range.
- **Course & Fee Details:** View courses offered by institutes and their fees.
- **Branch Management:** View institute branches and contact information.
- **Interactive Map:** Display branch locations using map integration.
- **User Authentication:** User registration, login, and logout.
- **User Dashboard:** Access account information.
- **Admin Panel:** Manage institutes, categories, courses, branches, contacts, and locations.

## Technologies Used

| Technology     | Purpose                |
| -------------- | ---------------------- |
| Python         | Backend programming    |
| Django         | Web framework          |
| SQLite         | Database               |
| HTML5          | Page structure         |
| CSS3           | Styling                |
| JavaScript     | Frontend functionality |
| Bootstrap 5    | Responsive UI          |
| MapLibre GL JS | Interactive maps       |
| OpenFreeMap    | Map tile services      |
| Git & GitHub   | Version control        |

## Project Structure

```text
CoachingHub/
│
├── accounts/
├── institutes/
├── config/
├── templates/
├── static/
├── manage.py
└── db.sqlite3
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/sagarrathore1789/CoachingHub.git
cd CoachingHub
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate
```

### 4. Install Django

```bash
pip install Django==6.0.7
```

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Create an administrator account

```bash
python manage.py createsuperuser
```

### 7. Run the development server

```bash
python manage.py runserver
```

Open the application in your browser:

`http://127.0.0.1:8000/`

## Admin Panel

Access the Django administration panel:

`http://127.0.0.1:8000/admin/`

Log in using the superuser credentials created during setup.

Administrators can manage institute records, categories, courses, branches, contacts, and geographical locations.

## Future Improvements

- Online institute registration and verification.
- Advanced institute comparison.
- Student reviews and ratings.
- Improved institute discovery features.
- Deployment to a production server.

## Project Status

Core development and major features have been completed. Deployment and further improvements can be added in future versions.

## Author

**Sagar Rathore**

BCA Student | Python & Django Developer

## Repository

[CoachingHub on GitHub](https://github.com/sagarrathore1789/CoachingHub)
