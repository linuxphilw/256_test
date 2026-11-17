from flask import render_template, redirect, url_for
from . import auth_bp
from .forms import NewUsers

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    form = NewUsers()
    if form.validate_on_submit():
        return "Create new user"
        # will have a redirect to /auth/login later
    return render_template('register.html', form=form)