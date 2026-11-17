from flask import Blueprint

auth_bp = Blueprint('auth',__name__,template_folder='templates',
                    url_prefix='/auth')

# import the blueprint routes at the end of file!
# The period represents THIS folder, ie *auth*
from . import routes