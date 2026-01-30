from app import create_app, db
from sqlalchemy import text

app = create_app()
with app.app_context():
    # Create tables (will create User table)
    db.create_all()
    
    # Manually add user_id column to incident_report if it doesn't exist
    try:
        with db.engine.connect() as conn:
            conn.execute(text("ALTER TABLE incident_report ADD COLUMN user_id INTEGER REFERENCES user(id)"))
            conn.commit()
            print("Successfully added user_id column to incident_report.")
    except Exception as e:
        print(f"Column might already exist or error: {e}")

    print("Database migration complete.")
