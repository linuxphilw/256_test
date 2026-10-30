import mysql.connector.errors
from flask import Flask, render_template, request, url_for, redirect, session
from flask_session import Session
from flask_argon2 import Argon2
import os
from dotenv import load_dotenv
from forms.get_authors import GetAuthors
from models.byauthorid import getbooksbyauthid
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY')

SESSION_TYPE='filesystem'
SESSION_COOKIE_HTTPONLY = True
# this only works if the site supports https
SESSION_COOKIE_SECURE = True
app.config.from_object(__name__)
Session(app)
argon2 = Argon2(app)

@app.route("/")
def index():
    return render_template('index.html')

@app.route('/byauthor', methods=['GET', 'POST'])
def showauthors():

    form = GetAuthors()
    if request.method == 'POST':
        if request.form['choose_author'] == None:
            return "Failed to choose an author"
        authorid = request.form['choose_author']
        dbpasswd = os.getenv('DB_PASSWORD')
        dbuser = os.getenv("USER_NAME")
        dbname = os.getenv("DB_NAME")
        books = getbooksbyauthid(authorid, dbuser, dbpasswd, dbname)

        return render_template('books.html', data=books)

    else:
        return render_template('byauthors.html',form=form)


if __name__ == "__main__":
    app.run()