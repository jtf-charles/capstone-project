# app/seed.py
from datetime import date
from werkzeug.security import generate_password_hash
from flask import Flask

from app.config import Config
from app.extensions import db
from app.models import User, Expense

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)
    return app

def seed():
    app = create_app()
    with app.app_context():
        print("Réinitialisation de la base…")
        db.drop_all()
        db.create_all()

        print("Création des utilisateurs…")
        users = []
        for username, pwd in [("alice","password1"), ("bob","password2"), ("caroline","secret123")]:
            u = User(username=username, password=generate_password_hash(pwd))
            db.session.add(u); users.append(u)
        db.session.commit()

        print("Création des dépenses…")
        sample = [
            ("Café équipe", 12.50, "Réunion", "2025-07-01"),
            ("Internet", 45.00, "Mensuel", "2025-07-03"),
            ("Papeterie", 20.00, "Bureau", "2025-07-05"),
            ("Transport", 8.00, "Taxi", "2025-07-06"),
            ("Déjeuner client", 35.20, "Repas", "2025-07-07"),
        ]
        for i, (title, amount, desc, d) in enumerate(sample):
            db.session.add(Expense(title=title, amount=amount, description=desc, date=d, user=users[i % len(users)].id))
        db.session.commit()

        print(f"Seed OK — Utilisateurs: {User.query.count()}, Dépenses: {Expense.query.count()}")

if __name__ == "__main__":
    seed()
