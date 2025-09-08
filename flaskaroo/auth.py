import functools

from flask import (
    Blueprint, flash, g, redirect, render_template, request, session, url_for
)
from werkzeug.security import check_password_hash, generate_password_hash

from flaskaroo.db import get_db

blueprint = Blueprint('auth', __name__, url_prefix='/auth')

# route to have user register with new username/password
@blueprint.route('/register', methods=('GET', 'POST'))
def register():
  # for post requests, create a new username/password
  if request.method == 'POST':
    username = request.form['username']
    password = request.form['password']
    db = get_db()
    error = None

    if not username:
      error = 'Username is required.'
    elif not password:
      error = 'Password is required.'

    if error is None:
      try:
        # insert user login information into the db, hashing the pw
        db.execute(
          "INSERT INTO user (username, password) VALUES (?, ?)",
          (username, generate_password_hash(password)),
        )
        db.commit()
      # integrity errors occur when the value already exists in the db
      except db.IntegrityError:
        error = f"User {username} is already registered."
      else:
        # redirect to the login page
        return redirect(url_for("auth.login"))

    # store the error msg so they can be retrieved when rendering the template
    flash(error)

  # renders the html page for the authorization
  return render_template('auth/register.html')

# route for logging into existing account
@blueprint.route('/login', methods=('GET', 'POST'))
def login():
  # for post requests, pass in the login info
  if request.method == 'POST':
    username = request.form['username']
    password = request.form['password']
    db = get_db()
    error = None

    # should just be one user with a unique username
    user = db.execute(
        'SELECT * FROM user WHERE username = ?', (username,)
    ).fetchone()

    if user is None:
      error = 'Incorrect username.'
    elif not check_password_hash(user['password'], password):
      error = 'Incorrect password.'

    # create a new session for the user, stored as cookie in browser
    if error is None:
      session.clear()
      session['user_id'] = user['id']
      return redirect(url_for('index'))

    flash(error)

  return render_template('auth/login.html')

# runs before any view function, no matter which URL is requested
@blueprint.before_app_request
def load_logged_in_user():
  userID = session.get('user_id')

  if userID is None:
    g.user = None
  else:
    # if there is an active user session stored as a cookie, resume that session with the user's data
    g.user = get_db().execute(
        'SELECT * FROM user WHERE id = ?', (userID,)
    ).fetchone()

# route for logging out of a user session
@blueprint.route('/logout')
def logout():
  session.clear()

  # return to the main page
  return redirect(url_for('index'))

# any interractions with the db require a login
# this function wraps the view passed in and checks if a user session is loaded, and redirects to login if not
def login_required(view):
  @functools.wraps(view)
  def wrapped_view(**kwargs):
    # redirect to login if no user session is loaded
    if g.user is None:
      return redirect(url_for('auth.login'))

    return view(**kwargs)

  return wrapped_view
