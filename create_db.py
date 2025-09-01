from app import app, db, AstroObject  # make sure your Flask app and db are imported correctly

with app.app_context():
    db.drop_all()   # WARNING: deletes all tables!
    db.create_all()
    print("Database created!")