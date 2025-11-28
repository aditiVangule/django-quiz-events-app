# Django Quiz Events App

A small web application built with Django and Tailwind CSS where users can take quizzes and view upcoming quiz events. Logged‑in users get a quiz history, staff users get a dashboard to manage quizzes/questions/answers, and a JSON API is available via Django REST Framework.

## Features

- Quiz listing and detail pages
- Dynamic questions and answer options (single and multiple choice)
- Automatic scoring and detailed result page
- Anonymous attempts with optional guest name
- User registration, login, logout, and profile
- Quiz history page for logged‑in users
- Events page listing upcoming quiz events
- Staff‑only dashboard to add quizzes, questions, and answer options
- Django admin for full management of all models
- API endpoints for quizzes, questions, answers, and user submissions (DRF)

## Tech Stack

- Python 3.12+
- Django 5.x
- SQLite (default)
- Django REST Framework
- Tailwind CSS (via CDN or optional build)

## Requirements

- Python 3.12 or later
- pip
- (Optional) Node.js and npm if you want to build Tailwind instead of using the CDN

## Project structure

Key files and folders:

- 'manage.py'                – Django management script
- 'quizproject/'             – Project config (settings, root URLs, WSGI)
- 'quizapp/'                 – Main application
  - 'models.py'              – Quiz, Question, Answer, Event, UserSubmission, UserAnswer
  - 'views.py'               – Page views (home, quizzes, attempt, result, events, history, dashboard)
  - 'urls.py'                – App URL routes
  - 'serializers.py'         – DRF serializers
  - 'api.py'                 – DRF viewsets and router
  - 'admin.py'               – Admin registration
  - 'templates/quizapp/'     – App templates (home, quiz_list, quiz_attempt, result, events, history, dashboard, profile, register)
- 'templates/registration/'  – Auth templates (login, password reset/change pages)
- 'static/'                  – Static assets (optional Tailwind build output)
- 'fixtures.json'            – Sample quizzes, questions, answers, and events
- 'requirements.txt'         – Python dependencies
- 'README.md'                – Project documentation

## Setup

1. Clone the repository:
    git clone <your-repo-url> quiz-events
    cd quiz-events

2. Create and activate a virtual environment:
    python -m venv venv
    source venv/bin/activate # Windows: venv\Scripts\activate

3. Install dependencies:
    pip install -r requirements.txt

4. Apply database migrations:
    python manage.py migrate

5. (Optional) Load sample data:
    python manage.py loaddata fixtures.json

6. Create a superuser:
    python manage.py createsuperuser

7. Run the development server:
    python manage.py runserver

8. Open the app in your browser at 'http://127.0.0.1:8000/'.

## Tailwind CSS

By default the templates load Tailwind via the official CDN in 'base.html', so no extra setup is required.

If you prefer a compiled CSS file:

1. Install Tailwind locally:
    npm init -y
    npm install -D tailwindcss
    npx tailwindcss init

2. Configure 'tailwind.config.js' to scan your templates (e.g. './templates/**/*.html' and './quizapp/templates/**/*.html').

3. Create 'static/src/input.css' with:
    @tailwind base;
    @tailwind components;
    @tailwind utilities;

4. Add a build script in 'package.json':
    "scripts": {
    "build:css": "tailwindcss -i ./static/src/input.css -o ./static/css/tailwind.css --minify"
    }

5. Build the CSS:
    npm run build:css

6. Update 'base.html' to load 'static/css/tailwind.css' instead of the CDN script.

## Usage

### Public

- **Home** ('/'): shows latest quizzes and upcoming events.
- **Quizzes** ('/quizzes/'): list of all quizzes.
- **Quiz attempt** ('/quiz/<id>/'): start a quiz, answer questions, and submit.
- **Result** ('/result/<submission_id>/'): see score, percentage, and per‑question feedback.
- **Events** ('/events/'): upcoming quiz events.

Guests can type a display name on the quiz page; this name is shown on the result and stored with the submission. If left empty, “Guest” is used.

### Authentication

- **Register** ('/register/'): create an account (username, email, password).
- **Login** ('/accounts/login/'): sign in.
- **Logout** ('/accounts/logout/'): sign out.
- **Profile** ('/profile/'): see basic account information.
- **History** ('/history/'): see quiz submissions for the logged‑in user.

### Staff / Admin

- **Admin site** ('/admin/'): full management of quizzes, questions, answers, events, and submissions.
- **Dashboard** ('/dashboard/'): staff‑only page to:
  - create new quizzes,
  - add questions (single or multiple choice),
  - add answer options and mark correct ones.

Mark a user as staff ('is_staff=True') in the admin to allow access to the dashboard.

## API (Django REST Framework)

Read‑only API endpoints:

- '/api/quizzes/' – list quizzes with nested questions and answers.
- '/api/quizzes/<id>/' – single quiz with questions and answers.
- '/api/questions/' – list of questions.
- '/api/answers/' – list of answers.

Authenticated endpoints:

- '/api/submissions/' – list and create submissions for the current logged‑in user.

You can explore the API using the Django REST Framework browsable interface in the browser.

## Tests

If you add tests, document how to run them:

    python manage.py test

## Sample data

The 'fixtures.json' file contains example quizzes, questions, answers, and one event.  
You can modify or extend this data or create more through the admin or the staff dashboard.