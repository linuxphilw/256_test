from functools import wraps
from flask import session, redirect, flash

def login_verify(login_status_sess_name: str="logged_in", account_status_sess_name: str="account_level", account_level_required: int=0):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            access_name = session.get(account_status_sess_name)
            if access_name == "basic":
                account_level = 1
            elif access_name == "admin":
                account_level = 2
            else:
                account_level = 0

            if session.get(login_status_sess_name, 'False') == False:
                flash("You need to login to access this page.")
                return redirect("/auth/login")
            elif account_level < account_level_required:
                flash(f"You do not have permission to access this page. {session.get(login_status_sess_name)}")
                return redirect("/")
            else:
                return func(*args, **kwargs)
        return wrapper
    return decorator
