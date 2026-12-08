import os
from flask_wtf import FlaskForm
# Note: many of these validators are not used on this form
from wtforms import StringField, IntegerField, PasswordField, RadioField, SelectField
from wtforms.fields.simple import SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, Length, NumberRange, Regexp, URL, InputRequired

from dotenv import load_dotenv

load_dotenv()

class NewUsers(FlaskForm):
    first_name = StringField('First Name:', validators=[DataRequired(), Length(2,30)])
    last_name = StringField('Last Name:', validators=[DataRequired(), Length(2,30)])
    user_email = StringField('Email:', validators=[DataRequired(), Email("Enter a valid email")])
    user_pass = PasswordField('Enter Password', validators=[DataRequired(),
                               EqualTo('confirm_pass', message="Passwords must match"), Length(8, 25)])
    confirm_pass = PasswordField('Repeat Password', validators=[DataRequired()])
    question_1 = StringField('Question 1:', validators=[DataRequired()])
    answer_1 = StringField('Answer 1:', validators=[DataRequired()])
    question_2 = StringField('Question 2:', validators=[DataRequired()])
    answer_2 = StringField('Answer 2:', validators=[DataRequired()])
    submit = SubmitField("Create your account")

class LoginUser(FlaskForm):
    user_name=StringField("Username:", validators=[DataRequired()])
    pass_word = PasswordField('Password:',validators=[DataRequired(), Length(8,25)] )
    submit = SubmitField("Log in!")