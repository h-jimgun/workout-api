from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import validates

db = SQLAlchemy()

# Many-to-Many association table
workout_exercises = db.Table('workout_exercises',
    db.Column('id', db.Integer, primary_key=True),
    db.Column('workout_id', db.Integer, db.ForeignKey('workouts.id'), nullable=False),
    db.Column('exercise_id', db.Integer, db.ForeignKey('exercises.id'), nullable=False),
    db.Column('reps', db.Integer),
    db.Column('sets', db.Integer),
    db.Column('duration_seconds', db.Integer)
)

class Exercise(db.Model):
    __tablename__ = 'exercises'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False, unique=True) # Table Constraint
    category = db.Column(db.String, nullable=False)
    equipment_needed = db.Column(db.Boolean, default=False)

    # Model Validation
    @validates('name')
    def validate_name(self, key, name):
        if len(name) < 3:
            raise ValueError("Exercise name must be at least 3 characters.")
        return name

class Workout(db.Model):
    __tablename__ = 'workouts'
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False)
    duration_minutes = db.Column(db.Integer, nullable=False)
    notes = db.Column(db.Text)

    # Model Validation
    @validates('duration_minutes')
    def validate_duration(self, key, duration):
        if duration <= 0:
            raise ValueError("Duration must be greater than 0.")
        return duration

    # Relationship
    exercises = db.relationship('Exercise', secondary=workout_exercises, backref='workouts')