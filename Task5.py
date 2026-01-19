from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.sql import func
import os

basedir = os.path.abspath(os.path.dirname(__file__))

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'data.sqlite')
db = SQLAlchemy(app)

class Users(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

@app.route('/')
def home():
    return render_template('home1.html')

@app.route('/create', methods=['GET', 'POST'])
def create_user():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        new_user = Users(username=username, email=email)
        db.session.add(new_user)
        db.session.commit()
        return "data inserted yeahboy successfull"
    else:
        return "data inserted nboy successfully"
    return 

@app.route('/')
def index():
    users = Users.query.all()
    return render_template('home2.html', users=users)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()   # ✅ CREATE TABLES
    app.run(debug=True)