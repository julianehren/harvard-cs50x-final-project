# Done on August 17-18 and 23-26, 2023

from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session
from flask_session import Session
from functools import wraps
from werkzeug.security import check_password_hash, generate_password_hash

import re

# Configure application
app = Flask(__name__)

# Configures Flask to store sessions on the local filesystem (i.e., disk) as opposed to storing them inside of (digitally signed) cookies, which is the default in Flask
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Create the database file via the command "sqlite3 bjjbuddy.db"
# Create all necessary tables in the database (for final tables see bottom of file)

# Configure CS50’s SQL module to use bjjbuddy.db
db = SQL("sqlite:///bjjbuddy.db")

# Initialize set of categories and positions
CATEGORIES = ["Defense", "Offense", "Other"]
POSITIONS =  ["Back", "Closed Guard", "Half Guard", "Knee-on-Belly", "Mount", "North South", "Open Guard", "Side Control", "Standing", "Turtle"]


def extract_video_id(url):

    patterns = [r'(http(s)?://)?(www\.)?youtube\.com/watch\?v=([a-zA-Z0-9_-]+)', r'(http(s)?://)?(www\.)?youtube\.com/v/([a-zA-Z0-9_-]+)', r'(http(s)?://)?(www\.)?youtu\.be/([a-zA-Z0-9_-]+)']
    video_id = None

    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            video_id = match.group(4)
            break

    if video_id:
        return video_id

    else:
        return None


def login_required(f):
    # Decorate routes to require login
    # http://flask.pocoo.org/docs/0.12/patterns/viewdecorators/
    @wraps(f)
    def decorated_function(*args, **kwargs):

        if session.get("user_id") is None:
            return redirect("/login")

        return f(*args, **kwargs)

    return decorated_function


@app.after_request
def after_request(response):
    # Disables caching of responses (provided you’re in debugging mode, which you are by default in the code50 codespace), lets us make a change to some file but our browser not notice
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/register", methods=["GET", "POST"])
def register():

    # Forget any user_id
    session.clear()

    # When form is submitted via POST, check for possible errors
    if request.method == "POST":

        # Check if username was submitted and not left blank
        # Data from e.g. the HTML form <input name="password" can be accessed in Python via request.form.get("password")
        if not request.form.get("username"):
            flash(f"Please provide a username.")
            return render_template("register.html")
        # Check if password was submitted and not left blank
        elif not request.form.get("password"):
            flash(f"Please provide a password.")
            return render_template("register.html")
        # Check if password confirmation was submitted
        elif not request.form.get("confirmation"):
            flash(f"Please confirm your password.")
            return render_template("register.html")
        # If password and password confirmation do not match, return an apology
        elif request.form.get("password") != request.form.get("confirmation"):
            flash(f"Passwords do not match. Please try again.", 400)
            return render_template("register.html")

        # Query database for username. Use db.execute (from CS50’s library) to query finance.db
        username_list = db.execute("SELECT * FROM users WHERE username = ?", request.form.get("username"))

        # If username is already taken, return an apology
        if len(username_list) == 1:
            flash(f"This username is already taken. Please pick a different one.")
            return render_template("register.html")

        # If no errors, we can move on to entering the user into the "users" database table
        # But before we do that, we need to make sure to never store plain text passwords in a database
        # To prevent that, we want to hash the user’s password with generate_password_hash (https://werkzeug.palletsprojects.com/en/2.3.x/utils/)
        # Once this is done, we can store the username together with the hash of the password in the database
        # Use db.execute to INSERT a new line into the database table of choice, consisting of the new username and hashed password
        db.execute("INSERT INTO users (username, hash) VALUES (?, ?)", request.form.get("username"), generate_password_hash(request.form.get("password")))

        # Once you’ve implemented register correctly, we should be able to register for an account and log in (since login/logout already work)
        # And we should be able to see our newly added rows in the database via sqlite3

        flash("Successfully registered! Please log in.")

        # Redirect to login page
        return render_template("login.html")

    # When requested via GET, display a registration form where user can register for an account
    # User reached route via GET (as by clicking a link or via a redirect)
    else:
        return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    """Log user in"""

    # Forget any user_id
    session.clear()

    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":

        # Ensure username was submitted
        if not request.form.get("username"):
            flash(f"Please provide a username.")
            return render_template("login.html")
        # Ensure password was submitted
        elif not request.form.get("password"):
            flash(f"Please provide a password.")
            return render_template("login.html")

        # Query database for username
        # Uses db.execute (from CS50’s library) to query finance.db
        rows = db.execute("SELECT * FROM users WHERE username = ?", request.form.get("username"))

        # Ensure username exists and password is correct
        # Uses check_password_hash to compare hashes of users’ passwords
        if len(rows) != 1 or not check_password_hash(rows[0]["hash"], request.form.get("password")):
            flash(f"Invalid username/password combination.")
            return render_template("login.html")

        # Remember which user has logged in by storing his or her user_id, an INTEGER, in session
        # That way, any of this file’s routes can check which user, if any, is logged in
        session["user_id"] = rows[0]["id"]

        flash("Successfully logged in!")

        # Once the user has successfully logged in, login will redirect to "/", redirecting the user to the home page
        return redirect("/")

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        return render_template("login.html")


@app.route("/logout")
def logout():
    """Log user out"""

    # Forget any user_id
    # Simply clears session, effectively logging a user out
    session.clear()

    flash("Successfully logged out!")

    # Redirect user to login form
    return render_template("login.html")


@app.route("/password", methods=["GET", "POST"])
@login_required
def password():

    # When form is submitted via POST, check for possible errors
    if request.method == "POST":

        # Check if new password was submitted and not left blank
        if not request.form.get("new_password"):
            flash(f"Please provide a new password.")
            return render_template("password.html")
        # Check if password confirmation was submitted and not left blank
        elif not request.form.get("confirmation"):
            flash(f"Please confirm your new password.")
            return render_template("password.html")
        # If new password and new password confirmation do not match, return an apology
        elif request.form.get("new_password") != request.form.get("confirmation"):
            flash(f"Passwords do not match. Please try again.")
            return render_template("password.html")

        # Update/overwrite old password's hash in "users" table with the new password's hash
        db.execute("UPDATE users SET hash = ? WHERE id = ?", generate_password_hash(request.form.get("new_password")), session["user_id"])

        flash(f"Your password was changed successfully!")

        return redirect("/")

    # When requested via GET, display a registration form, where user can register for an account
    # User reached route via GET (as by clicking a link or via redirect)
    else:
        return render_template("password.html")


@app.route("/", methods=["GET", "POST"])
@login_required
def index():

    if request.method == "POST":

        # Handle case in which site was reached by post due to pressing the delete button
        if request.form.get("delete"):
            # Get value of the triggered delete button
            move_to_delete = request.form.get("delete")
            flash(f'Successfully deleted "{move_to_delete}"')
            db.execute("DELETE FROM moves WHERE user_id = ? AND title = ?", session["user_id"], move_to_delete)
            updated_moves = db.execute("SELECT category, position, title, link, link_id FROM moves WHERE user_id = ?", session["user_id"])
            return render_template("index.html", categories=CATEGORIES, positions=POSITIONS, moves=updated_moves)

        # Get filter form data
        filtered_category = request.form.get("category_filter")
        filtered_position = request.form.get("position_filter")

        if filtered_category == "category" and filtered_position == "position":
            unfiltered_moves = db.execute("SELECT category, position, title, link, link_id FROM moves WHERE user_id = ?", session["user_id"])
            return render_template("index.html", categories=CATEGORIES, positions=POSITIONS, moves=unfiltered_moves)

        if filtered_category == "category":
            filtered_moves = db.execute("SELECT category, position, title, link, link_id FROM moves WHERE user_id = ? AND position = ?", session["user_id"], filtered_position)
            return render_template("index.html", categories=CATEGORIES, positions=POSITIONS, moves=filtered_moves)

        if filtered_position == "position":
            filtered_moves = db.execute("SELECT category, position, title, link, link_id FROM moves WHERE user_id = ? AND category = ?", session["user_id"], filtered_category)
            return render_template("index.html", categories=CATEGORIES, positions=POSITIONS, moves=filtered_moves)

        filtered_moves = db.execute("SELECT category, position, title, link, link_id FROM moves WHERE user_id = ? AND category = ? AND position = ?", session["user_id"], filtered_category, filtered_position)
        flash("Moves filtered successfully!")
        return render_template("index.html", categories=CATEGORIES, positions=POSITIONS, moves=filtered_moves)

    else:
        unfiltered_moves = db.execute("SELECT category, position, title, link, link_id FROM moves WHERE user_id = ?", session["user_id"])
        return render_template("index.html", categories=CATEGORIES, positions=POSITIONS, moves=unfiltered_moves)


@app.route("/add", methods=["GET", "POST"])
@login_required
def add():

    if request.method == "POST":
        # Get add form data
        category = request.form.get("category_select")
        position = request.form.get("position_select")
        title = request.form.get("title")
        link = request.form.get("link")

        # Make sure no fields are left empty
        if  category == "category":
            flash("Please select a category for the move you want to add.")
            return render_template("add.html", categories=CATEGORIES, positions=POSITIONS)
        elif position == "position":
            flash("Please select a position for the move you want to add.")
            return render_template("add.html", categories=CATEGORIES, positions=POSITIONS)
        elif title == "":
            flash("Please provide a title for the move you want to add.")
            return render_template("add.html", categories=CATEGORIES, positions=POSITIONS)
        elif link == "":
            flash("Please provide a link for the move you want to add.")
            return render_template("add.html", categories=CATEGORIES, positions=POSITIONS)

        video_id = extract_video_id(link)

        if video_id == None:
            flash("Please provide YouTube link with proper formattig.")
            return render_template("add.html", categories=CATEGORIES, positions=POSITIONS)

        link = f"https://www.youtube.com/watch?v={video_id}"

        # Update moves table by adding move to database, run SQL statement on database to add move
        db.execute("INSERT INTO moves (user_id, category, position, title, link, link_id) VALUES (?, ?, ?, ?, ?, ?)", session["user_id"], category, position, title, link, video_id)

        # Layout.html includes support for Flask’s message flashing so that you can relay messages from one route to another for the user to see
        flash("Successfully added move to database!")

        # Upon completion, redirect the user to the home page
        return redirect("/")

    else:
        return render_template("add.html", categories=CATEGORIES, positions=POSITIONS)


@app.route("/send", methods=["GET", "POST"])
@login_required
def send():

    if request.method == "POST":

        # Get form data
        sender = request.form.get("sender")
        receiver = request.form.get("receiver")
        message = request.form.get("message")

        own_username = db.execute("SELECT username FROM users WHERE id = ?", session["user_id"])[0]["username"]
        users_list_of_dicts = db.execute("SELECT username FROM users")

        # Ensure all fieldds are filled out
        if sender == "":
            flash("Please provide sender's username.")
            return render_template("send.html")
        elif receiver == "":
            flash("Please provide receiver's username.")
            return render_template("send.html")
        elif message == "":
            flash("Cannot send empty message.")
            return render_template("send.html")
        # Ensure sender == own username
        elif sender != own_username:
            flash(f"Sender's username does not match your own username.")
            return render_template("send.html")
        # Ensure receiver is not equal to own username
        elif receiver == own_username:
            flash("Cannot send message to yourself.")
            return render_template("send.html")

        # Ensure receiver is in list of registered users
        user_list = []
        # For each dictionary in the list, it will iterate over the keys and print its values.
        for dict_item in users_list_of_dicts:
            for key in dict_item:
                user_list.append(dict_item[key])
        if receiver not in user_list:
            flash("Specified receiver does not exist in the BJJBuddy database.")
            return render_template("send.html")

        receiver_id = db.execute("SELECT id FROM users WHERE username = ?", receiver)[0]["id"]
        db.execute("INSERT INTO messages (sender_username, sender_id, receiver_username, receiver_id, message) VALUES (?, ?, ?, ?, ?)", sender, session["user_id"], receiver, receiver_id, message)

        flash(f"Message to {receiver} sent successfully!")

        return redirect("/")

    else:
        return render_template("send.html")


@app.route("/inbox")
@login_required
def inbox():

    inbox = db.execute("SELECT stamp, sender_username, receiver_username, message, stamp FROM messages WHERE receiver_id = ?", session["user_id"])
    return render_template("inbox.html", inbox=inbox)


@app.route("/outbox")
@login_required
def outbox():

    outbox = db.execute("SELECT stamp, sender_username, receiver_username, message, stamp FROM messages WHERE sender_id = ?", session["user_id"])
    return render_template("outbox.html", outbox=outbox)


"""
CREATE TABLE users (
      id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
      username TEXT NOT NULL,
      hash TEXT NOT NULL);

CREATE TABLE moves (
      move_id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
      user_id INTEGER NOT NULL,
      category TEXT NOT NULL,
      position TEXT NOT NULL,
      title TEXT NOT NULL,
      link TEXT NOT NULL,
      link_id TEXT,
      timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
      FOREIGN KEY (user_id) REFERENCES users(id));

CREATE TABLE messages (
      message_id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
      sender_id INTEGER NOT NULL,
      receiver_id INTEGER NOT NULL,
      sender_username TEXT NOT NULL,
      receiver_username TEXT NOT NULL,
      message TEXT NOT NULL,
      stamp DATETIME DEFAULT CURRENT_TIMESTAMP,
      FOREIGN KEY (sender_id) REFERENCES users(id),
      FOREIGN KEY (receiver_id) REFERENCES users(id));
"""