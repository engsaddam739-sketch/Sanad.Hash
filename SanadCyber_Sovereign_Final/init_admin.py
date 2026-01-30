from app import create_app, db
from app.database import AdminUser

app = create_app()
with app.app_context():
    db.create_all()
    if not AdminUser.query.filter_by(username='admin').first():
        u = AdminUser(username='admin')
        u.set_password('Sanad2026')
        db.session.add(u)
        db.session.commit()
        print('Admin user created successfully.')
    else:
        print('Admin user already exists.')
