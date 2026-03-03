# Personal Blog

A full-stack Personal Blog web application inspired by the roadmap.sh project idea, built with Django and a real database instead of static JSON storage.

## 🚀 Features

- Create, read, update, and delete articles (CRUD)
- Persistent data storage using a real database
- Admin panel for managing all articles
- Regular user side for viewing and interacting with posts
- Dynamic rendering of articles using JavaScript
- JSON data handling between backend and frontend

## 🛠 Tech Stack

- Python
- Django
- HTML
- CSS
- JavaScript
- SQLite (default Django database)

## 👤 Roles

### Admin
- Add new articles
- Edit existing articles
- Delete articles
- Full content control

### Regular User
- View articles
- Browse blog content

## 📦 Installation

```bash
git clone <your-repo-link>
cd personal-blog
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver