from flask import render_template, redirect, url_for, request, flash, session
from . import auth_bp
from .forms import NewUsers, LoginUser
from .models import insert_user, login_user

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
    session['logged_in'] = False
    form = LoginUser()
    if form.validate_on_submit():
        username = request.form.get('user_name', "")
        password = request.form.get('pass_word', "")
        results = login_user(username, password)


        if results['error'] == "NO USER":
            flash("No Such User")
            return redirect('/auth/register')
        elif results['verifystatus'] == "pending":
            # Have to edit template to use the flash
            flash("Your account has not been verified yet, please check your email")
            return redirect('/auth/login')
        elif results['error'] == "None":
            flash(f"Successfully logged in as {results['status']}")
            session['logged_in'] = True
            session['account_level'] = results['status']
            return redirect('/')

        # return results
        # will have a redirect to /auth/login later
    return render_template('login.html', form=form)