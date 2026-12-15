from . import add_bp
from .forms import AddAuthor
from flask import request, redirect, render_template
from login_check import login_verify


@add_bp.route('/author', methods=['GET', 'POST'])
@login_verify('logged_in','account_level', 2)
def add_author():
    form = AddAuthor()
    if request.method == 'POST':
        if form.validate_on_submit():
            return "author added"

    return render_template('new_author.html', form=form)

@add_bp.route('/publisher', methods=['GET', 'POST'])
@login_verify('logged_in','account_level', 1)
def add_publisher():
    #form = AddAuthor()
    if request.method == 'POST':
        return "publisher added"

    return "Add a publisher"