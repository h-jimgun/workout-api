# Flask SQLAlchemy Workout API

## Description
A Flask REST API for tracking workouts and exercises using SQLAlchemy and Marshmallow.

## Setup
1. `python3 -m venv venv`
2. `source venv/bin/activate`
3. `pip install flask flask-sqlalchemy flask-migrate marshmallow`
4. `export FLASK_APP=app.py`
5. `flask db init && flask db migrate -m "init" && flask db upgrade`
6. `python seed.py`
7. `python app.py`

## How to Test in the Browser
Once the server is running, you can view the seeded data by navigating to:
- **View all workouts:** `http://127.0.0.1:5555/workouts`
- **View all exercises:** `http://127.0.0.1:5555/exercises`

## Endpoints
- `GET /workouts`
- `GET /workouts/<id>`
- `POST /workouts`
- `DELETE /workouts/<id>`
- `GET /exercises`
- `GET /exercises/<id>`
- `POST /exercises`
- `DELETE /exercises/<id>`
- `POST /workouts/<workout_id>/exercises/<exercise_id>/workout_exercises`