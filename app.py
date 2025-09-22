from flask import Flask, render_template, request, redirect, send_from_directory
import mysql.connector
import os

app = Flask(__name__)

# MySQL connection setup
db = mysql.connector.connect(
    host="localhost",
    user="root",  # apna MySQL username
    password="deep_mysql@25",  # apna MySQL password
    database="rake_db"  # apna DB name
)
cursor = db.cursor(dictionary=True)

# Serve CSS from templates folder (design break na ho)
@app.route('/style.css')
def serve_css():
    return send_from_directory(os.path.join(app.root_path, 'templates'), 'style.css')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/Rake_in', methods=['GET', 'POST'])
def Rake_in():
    if request.method == 'POST':
        datetime_range = request.form['datetime_range']
        train_no = request.form['train_no']
        track_no = request.form['track_no']

        sql = "INSERT INTO Rake_in (datetime_range, train_no, track_no) VALUES (%s, %s, %s)"
        cursor.execute(sql, (datetime_range, train_no, track_no))
        db.commit()

        return redirect('/Rake_in_table')

    return render_template('Rake_in.html')

@app.route('/Rake_out', methods=['GET', 'POST'])
def Rake_OUT():
    if request.method == 'POST':
        datetime_range = request.form['datetime_range']
        train_no = request.form['train_no']
        track_no = request.form['track_no']

        sql = "INSERT INTO Rake_out (datetime_range, train_no, track_no) VALUES (%s, %s, %s)"
        cursor.execute(sql, (datetime_range, train_no, track_no))
        db.commit()

        return redirect('/Rake_out_table')

    return render_template('Rake_out.html')

@app.route('/Rake_in_table')
def Rake_in_table():
    cursor.execute("SELECT * FROM Rake_in_table")
    data = cursor.fetchall()
    return render_template('Rake_in_table.html', rows=data)

@app.route('/Rake_out_table')
def Rake_out_table():
    cursor.execute("SELECT * FROM rake_out_table    ")
    data = cursor.fetchall()
    return render_template('Rake_out_table.html', rows=data)

# Home page (index)
# @app.route('/', methods=['GET'])
# def home():
#     return render_template('index.html')

# # Rake_in form page
# @app.route('/Rake_in', methods=['GET'])
# def Rake_in():
#     return render_template('Rake_in.html')

# # Rake_out form page
# @app.route('/Rake_OUT', methods=['GET'])
# def Rake_OUT():
#     return render_template('Rake_OUT.html')

# # Rake_in table page
# @app.route('/Rake_in_table', methods=['GET'])
# def Rake_in_table():
#     return render_template('Rake_in_table.html')

# # Rake_out table page
# @app.route('/Rake_out_table', methods=['GET'])
# def Rake_out_table():
#     return render_template('Rake_out_table.html')



if __name__ == '__main__':
    app.run(debug=True)
