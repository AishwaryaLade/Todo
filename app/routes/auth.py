from click import password_option
from flask import Blueprint,render_template,request,redirect,url_for,flash,session
from app import db
from app.models import User

auth_bp=Blueprint('auth',__name__)


@auth_bp.route('/login',methods=["GET","POST"])
def login():
    if request.method =="POST":
        email = request.form.get('email')
        password = request.form.get('password')

        user=User.query.filter_by(email=email).first()

        if user and user.check_password(password):
            session['email']=user.email
            session['password']=user.password
            flash("login successful")
            return redirect(url_for('tasks.view_tasks'))
           
        else:
            flash("invalid credintials")
            return render_template('login.html')
    return render_template('login.html')



@auth_bp.route("/logout")
def logout():
    session.clear()
    # flash("Logged out", "info")
    return redirect(url_for('auth.login'))
    
@auth_bp.route("/Register",methods=["GET","POST"])
def Register():
    if request.method=="POST":
        name=request.form.get("name")
        email=request.form.get("email")
        password=request.form.get("password")
        existing=User.query.filter_by(email=email).first()
        if existing:
            flash("user already exits")
            return render_template("register.html")
        
        new_user=User(name,email,password)
        db.session.add(new_user)
        db.session.commit()
        flash("registration scuccessful")
        return redirect(url_for("auth.login"))
    return render_template("register.html")