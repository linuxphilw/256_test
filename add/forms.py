import os
from flask_wtf import FlaskForm
# Note: many of these validators are not used on this form
from wtforms import StringField, IntegerField, PasswordField, RadioField, SelectField
from wtforms.fields.simple import SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, Length, NumberRange, Regexp, URL, InputRequired

from dotenv import load_dotenv

load_dotenv()

class AddAuthor(FlaskForm):
    first_name= StringField("Author First Name:", validators=[DataRequired(), Length(max=30)])
    last_name = StringField('Author Last Name:',validators=[DataRequired(), Length(2,30)] )
    submit = SubmitField("Add New Author")