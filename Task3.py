from flask import Flask, render_template, request
app = Flask(__name__)

@app.route('/')
def login_form():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def welcome():
    username = request.form['username']
    email = request.form['email']
    return "Welcome, {}! Your email is {}.".format(username, email)

if __name__ == '__main__':
    app.run(debug=True)
