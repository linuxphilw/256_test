from . import add_bp
from .forms import AddAuthor
from flask import request, redirect, render_template
#from .models import
#This should come from the .forms, so can be removed later


@add_bp.route('/author', methods=['GET', 'POST'])
def add_author():
    form = AddAuthor()
    if request.method == 'POST':
        if form.validate_on_submit():
            return "author added"

    return render_template('new_author.html', form=form)