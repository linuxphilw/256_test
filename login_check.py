from functools import wraps
from flask import session, redirect, flash

def login_verify(login_status_sess_name: str="logged_in", account_status_sess_name: str="account_level", account_level_required: str="basic"):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            if session.get(login_status_sess_name) == False:
                flash("You need to login to access this page.")
                return redirect("/login")
            elif session.get(account_status_sess_name) != account_level_required:
                flash("You do not have permission to access this page.")
                return redirect("/")
            else:
                return func(*args, **kwargs)
        return wrapper
    return decorator
