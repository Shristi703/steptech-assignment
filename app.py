from flask import Flask, render_template, request, redirect
from flask_mysqldb import MySQL

app = Flask(__name__)

# Database configuration
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'users'

mysql = MySQL(app)


@app.route('/hello')
def hello():
    return "Hello, World!"


@app.route('/users')
def users():

    cur = mysql.connection.cursor()

    cur.execute("SELECT * FROM users")

    data = cur.fetchall()

    cur.close()

    return render_template('users.html', users=data)


@app.route('/new_user', methods=['GET', 'POST'])
def new_user():

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        role = request.form['role']

        cur = mysql.connection.cursor()

        cur.execute(
            "INSERT INTO users(name,email,role) VALUES(%s,%s,%s)",
            (name, email, role)
        )

        mysql.connection.commit()

        cur.close()

        return redirect('/users')

    return render_template('new_user.html')


@app.route('/users/<int:id>')
def user_detail(id):

    cur = mysql.connection.cursor()

    cur.execute("SELECT * FROM users WHERE id=%s", (id,))

    user = cur.fetchone()

    cur.close()

    if user:

        return render_template('user_detail.html', user=user)

    return "User not found"


if __name__ == '__main__':
    app.run(debug=True)