from flask import Flask, render_template, request, redirect, session, flash
from datetime import datetime, timezone, timedelta
import sqlite3
import pickle
import random

app = Flask(__name__)
app.secret_key = 'super secret key'

# Model prefetch
modelpath = './final_model.pickle'
model = pickle.load(open(modelpath, 'rb'))


def predict_label(data):
    pred1 = model.predict([data])
    print(pred1)
    if pred1[0] == 0:
        prediction = 'No depression'
    else:
        prediction = 'Depression'
    return prediction


def create_tables_if_not_exist():
    with sqlite3.connect('postpatrum.db') as conn:
        cursor = conn.cursor()
        cursor.execute('''CREATE TABLE IF NOT EXISTS registration (
                            id INTEGER PRIMARY KEY,
                            name TEXT,
                            password INTEGER
                        )''')
        cursor.execute('''CREATE TABLE IF NOT EXISTS suggestions (
                            id INTEGER PRIMARY KEY,
                            name TEXT,
                            prediction TEXT,
                            suggestion1 TEXT,
                            suggestion2 TEXT,
                            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                        )''')
        conn.commit()


# Initialize tables
create_tables_if_not_exist()


# routes
@app.route("/", methods=['GET', 'POST'])
def main(msg=None):
    try:
        if request.method == 'POST':
            if 'username' in request.form and 'password' in request.form:
                username = request.form['username']
                password = request.form['password']

                with sqlite3.connect('postpatrum.db') as users:
                    cursor = users.cursor()
                    cursor.execute("SELECT * FROM registration WHERE name = ?", (username,))
                    data = cursor.fetchall()[0]

                if username == data[1] and password == data[2]:
                    session['username'] = username
                    msg = 'you have successfully logged-in'
                    return render_template('index.html', msg=msg)

            return render_template('sign-in.html', msg1=msg)
    except:
        flash("Please register first or enter correct credentials.")
    return render_template('sign-in.html', msg="")


@app.route("/submit", methods=['GET', 'POST'])
def get_output():
    if request.method == 'POST':
        age = int(request.form.get('age'))
        sad_tearful = int(request.form.get('sad_tearful'))
        irritable = int(request.form.get('irritable'))
        trouble_sleeping = int(request.form.get('trouble_sleeping'))
        concentration_decision = int(request.form.get('concentration_decision'))
        anxious = int(request.form.get('anxious'))
        # appetite = int(request.form.get('appetite'))
        guilt = int(request.form.get('guilt'))
        bondingproblem = int(request.form.get('bondingproblem'))
        data = [age, sad_tearful, irritable, trouble_sleeping, concentration_decision,
                anxious, guilt, bondingproblem]
        print(data)
        prediction = predict_label(data)
        session['prediction'] = prediction

        if prediction == 'No depression':
            suggestion1 = "Great Going...! "
            suggestion2 = "Keep it up....! "

            session['suggestion1'] = suggestion1
            session['suggestion2'] = suggestion2
        else:
            suggestion_gr1 = [
                'https://www.acog.org/womens-health/experts-and-stories/the-latest/bonding-with-your-newborn-heres-what-to-know-if-you-dont-feel-connected-right-away',
                'https://www.tommys.org/pregnancy-information/after-birth/bonding-your-baby',
                'https://www.webmd.com/parenting/baby/forming-a-bond-with-your-baby-why-it-isnt-always-immediate',
                'https://www.whattoexpect.com/first-year/ask-heidi/week-1/postpartum-bonding.aspx',
                'https://images.app.goo.gl/AQxgx1MmL6bEEAFWA',
                'https://images.app.goo.gl/s3mMNgRkxkjz6Fpo8',
                'https://images.app.goo.gl/3p3mkxMs2fPoUygQ9',
                'https://images.app.goo.gl/eakzQew2bS7LgPwD9',
                'https://youtu.be/rA5G7gVDozU?si=nu-BWrgy0mk1ZNhV',
                'https://youtu.be/WRQiCcH351E?si=1IWHHxQxJUALoj_Q',
                'https://images.app.goo.gl/gKibu5xCn88ccggZ7',
                'https://images.app.goo.gl/6TRA4usa4Txwwj5G7',
                'https://images.app.goo.gl/GEmdgVrEvStRT1wS9',
                'https://images.app.goo.gl/B576Vw9vncD7WfBW7',
                'https://images.app.goo.gl/gaczccDV2kMt8mFq7']
            suggestion_gr2 = [
                'https://www.acog.org/womens-health/experts-and-stories/the-latest/bonding-with-your-newborn-heres-what-to-know-if-you-dont-feel-connected-right-away',
                'https://www.tommys.org/pregnancy-information/after-birth/bonding-your-baby',
                'https://www.webmd.com/parenting/baby/forming-a-bond-with-your-baby-why-it-isnt-always-immediate',
                'https://www.whattoexpect.com/first-year/ask-heidi/week-1/postpartum-bonding.aspx',
                'https://images.app.goo.gl/AQxgx1MmL6bEEAFWA',
                'https://images.app.goo.gl/s3mMNgRkxkjz6Fpo8',
                'https://images.app.goo.gl/3p3mkxMs2fPoUygQ9',
                'https://images.app.goo.gl/eakzQew2bS7LgPwD9',
                'https://youtu.be/rA5G7gVDozU?si=nu-BWrgy0mk1ZNhV',
                'https://youtu.be/WRQiCcH351E?si=1IWHHxQxJUALoj_Q',
                'https://images.app.goo.gl/gKibu5xCn88ccggZ7',
                'https://images.app.goo.gl/6TRA4usa4Txwwj5G7',
                'https://images.app.goo.gl/GEmdgVrEvStRT1wS9',
                'https://images.app.goo.gl/B576Vw9vncD7WfBW7',
                'https://images.app.goo.gl/gaczccDV2kMt8mFq7']

            suggestion1 = random.choice(suggestion_gr1)
            suggestion2 = random.choice(suggestion_gr2)

            session['suggestion1'] = suggestion1
            session['suggestion2'] = suggestion2

        name = session['username']
        prediction = session['prediction']
        suggestion1 = session['suggestion1']
        suggestion2 = session['suggestion2']
        ist = timezone(timedelta(hours=5, minutes=30))  # UTC+5:30 for IST
        timestamp_ist = datetime.now(ist).strftime('%Y-%m-%d %H:%M:%S')
        with sqlite3.connect('postpatrum.db') as users:
            cursor = users.cursor()
            cursor.execute("INSERT INTO suggestions \
                                       (name, prediction, suggestion1, suggestion2, timestamp) \
                                       VALUES (?,?,?,?,?)",
                           (name, prediction, suggestion1, suggestion2, timestamp_ist))
            users.commit()

        return render_template("prediction.html", prediction=prediction, sg1=suggestion1, sg2=suggestion2)
    else:
        return render_template("index.html")


@app.route("/registration", methods=['GET', 'POST'])
def add_new_user():
    if request.method == 'POST':
        username = request.form['Rusername']
        password = request.form['Rpassword']

        with sqlite3.connect('postpatrum.db') as users:
            cursor = users.cursor()
            cursor.execute("SELECT * FROM registration WHERE name = ?", (username,))

        if cursor.fetchone() is not None:
            msg = "That username is already taken..."
            return render_template("sign-in.html", msg=msg)


        else:
            with sqlite3.connect('postpatrum.db') as users:
                cursor = users.cursor()
                cursor.execute("INSERT INTO registration \
                               (name, password) VALUES (?,?)",
                               (username, password))
                users.commit()
            msg = "You have successfully registered...!"
            return render_template('sign-in.html', msg=msg)

    return render_template("sign-in.html")


@app.route("/display", methods=['GET', 'POST'])
def display(alert_message=None):
    name = session['username']
    # prediction = session['prediction']
    alert_message = flash('message', None)
    if name == 'admin':
        with sqlite3.connect('postpatrum.db') as users:
            cursor = users.cursor()
            cursor.execute("SELECT * FROM suggestions")
            output = cursor.fetchall()
            print(output)
        return render_template('display-data-admin.html', output=output, user=name, alert_message=alert_message)
    else:
        with sqlite3.connect('postpatrum.db') as users:
            cursor = users.cursor()
            cursor.execute("SELECT * FROM suggestions WHERE name = ?", (name,))
            output = cursor.fetchall()
            print(output)
        return render_template('display-data.html', output=output, user=name, alert_message=alert_message)


@app.route("/log_out", methods=['GET', 'POST'])
def log_out():
    session.pop('username')
    msg = 'You have successfully logged-out....!'
    return render_template('sign-in.html', msg=msg)


@app.route("/delete_record", methods=['POST'])
def delete_record():
    if 'username' not in session or session['username'] != 'admin':
        alert_message = "You do not have permission to delete records."
        flash(alert_message)
        return redirect('/')

    rowid = request.form['rowid']
    delPass = request.form['delPass']

    with sqlite3.connect('postpatrum.db') as users:
        cursor = users.cursor()
        cursor.execute("SELECT * FROM suggestions WHERE id = ?", (rowid,))
        record = cursor.fetchone()

    if record is None:
        alert_message = "Record with ID {} does not exist.".format(rowid)
        flash(alert_message)
        return redirect('/display')

    if delPass == "Admin@DeleteOk1":
        with sqlite3.connect('postpatrum.db') as users:
            cursor = users.cursor()
            cursor.execute("DELETE FROM suggestions WHERE id = ?", (rowid,))
        alert_message = "Record deleted successfully."
        flash(alert_message)
    else:
        alert_message = "Incorrect password for deletion."
        flash(alert_message)

    return redirect('/display')



if __name__ == '__main__':
    # app.debug = True
    app.run(debug=True)
