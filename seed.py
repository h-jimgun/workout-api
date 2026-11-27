from app import app
from models import db, Exercise, Workout
import datetime

with app.app_context():
    # Clear existing data
    db.drop_all()
    db.create_all()

    # Create exercises
    e1 = Exercise(name="Push Ups", category="Strength", equipment_needed=False)
    e2 = Exercise(name="Running", category="Cardio", equipment_needed=False)
    db.session.add_all([e1, e2])
    db.session.commit()

    # Create workouts
    w1 = Workout(date=datetime.date(2023, 10, 1), duration_minutes=45, notes="Morning workout")
    w1.exercises.append(e1) # Use the relationship to add
    w2 = Workout(date=datetime.date(2023, 10, 2), duration_minutes=30, notes="Evening run")
    w2.exercises.append(e2)
    
    db.session.add_all([w1, w2])
    db.session.commit()
    print("Seeded successfully!")