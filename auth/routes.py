from flask import render_template, redirect, url_for
from . import auth_bp
from .forms import NewUsers, LoginUser

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    form = NewUsers()
    if form.validate_on_submit():
        return "Create new user"
        # will have a redirect to /auth/login later
    return render_template('register.html', form=form)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginUser()
    if form.validate_on_submit():
        return "User logged in! Not yet!"
        # will have a redirect to /auth/login later
    return render_template('login.html', form=form)