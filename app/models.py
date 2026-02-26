from sqlalchemy import PrimaryKeyConstraint
from app import db

class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    status = db.Column(db.String(50), default="Pending")


class User(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(200), nullable=False)
    email=db.Column(db.String(200), nullable=False)
    password=db.Column(db.String(200), nullable=False)
    
    def __init__(self,name,email,password):
        self.name=name
        self.email=email
        self.password=password

    def check_password (self,password):
        return self.password==password