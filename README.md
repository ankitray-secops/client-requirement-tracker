# client-requirement-tracker
Flask web app where clients submit change requests and developers track their status. Built with Python, SQLite and pytest.

## Why I built it
At my QA and client coordination role, requests were passed to developers by hand. This app puts that process in one place.

## Features
- Signup and login with hashed passwords
- Client and developer roles with separate access
- Submit requests (type, priority, description)
- Developers update status; dashboard filters by status
- 20 pytest tests
  
## Tech Stack
Python, Flask, SQLite, HTML, CSS, pytest, Git

## Run locally
    pip install -r requirements.txt
    python app.py

## Run tests
    pytest

## What I learned / next steps
- Learned Flask routes, sessions, SQL queries and pytest
- Next: JSON API endpoints, pagination

## Author
Ankit Ray | LinkedIn: www.linkedin.com/in/ankit-ray-5b4721253
