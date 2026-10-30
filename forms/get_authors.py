from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, PasswordField, RadioField, SelectField
from wtforms.fields.simple import SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, Length, NumberRange, Regexp, URL, InputRequired
from models.getauthors import getauthors
# from dotenv import load_dotenv
import os

from dotenv import dotenv_values
config = dotenv_values(".env")

class GetAuthors(FlaskForm):
    # dbpasswd = os.getenv('DB_PASSWORD')
    # dbuser = os.getenv("USER_NAME")
    # dbname = os.getenv("DB_NAME")
    author_list = getauthors('', config)
    author_list.insert(0,(None, "Choose an author"))
    choose_author = SelectField("Choose your author", choices=author_list, validators=[DataRequired()])
    submit = SubmitField("Search by Author")