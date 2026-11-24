from flask import render_template, redirect, url_for, request
from . import auth_bp
from .forms import NewUsers, LoginUser
from .models import insert_user

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    form = NewUsers()
    if request.method == 'POST':
        if form.validate_on_submit():
            form_values = request.form.to_dict()
            if insert_user(form_values):
                return redirect('/auth/login')
            else:
                return 'User already exists <a href="/auth/register">Try again</a>'
            # will have a redirect to /auth/login later
    return render_template('register.html', form=form)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginUser()
    if form.validate_on_submit():
        return "User logged in! Not yet!"
        # will have a redirect to /auth/login later
    return render_template('login.html', form=form)