from flask import Blueprint

add_bp = Blueprint('add',__name__,template_folder='templates',
                    url_prefix='/add')

# import the blueprint routes at the end of file!
# The period represents THIS folder, ie *auth*
from . import routes