from app import create_app,db
from app.models import Task,User


app=create_app()

with app.app_context():
    db.create_all()  # consa app return kar rahe track

if __name__=='__main__': #yeh ensure karne ke liye ki code
    app.run(debug=True)