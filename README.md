# 🥋 BJJBUDDY

---

## **Video Demo:**

https://youtu.be/g1_m4b5HUPg

---

## **Description:**

Web-based application using HTML, CSS, JavaScript, a SQL database as well as Flask and Python.

With the app, one can keep track of promising Brazilian Jiu-Jitsu techniques that one wants to reference in the training room. After registering for an account with a username and password, one can log in and start adding moves to one's database.

To add a move, one needs to specify a category (e.g. Offense, Defense), a position (e.g. mount, knee-on-belly) as well as a title and a YouTube video link. Once added, the move shows up on the homepage with all relevant details and even a thumbnail preview for ease of use.

With many techniques in the database, one can then filter through the moves by category and/or position, to only see moves for the positions one wants to work on at the moment. Once a move is no longer relevant or has ben mastered, it can be deleted and kicked out of the database with the click of a button.

Besides the technique library functionality, BJJBUDDY also allows the user to send messages to and receive messages from other users. By doing so, one can share interesting techniques with friends or training partners to help them advance their BJJ game to the next level as well.

---

## **Project Files Overview:**

### `app.py`
- This is the main application file and is written in Python. It defines what happens when people visit certain HTML files ("routes") via different methods like GET or POST. It brings everything together, is responsible for all the small little flash messages on the screen if something has been done successfully or not, holds the function that checks if provided urls are in the desired YouTube format (using regular expressions). Also in here, sessions are being kept track of so that the currently logged in user can only see information that is meant for their eyes and not other users' contents.

### `bjjbuddy.db`
- This is the database file that stores all the information the app uses. It holds a users table in which all users and their respective passwords are stored. It also holds a messages table in which all the messages that are sent between users are stored with sender's and recipient's information. Lastly, there is of course a moves table in the database that stores all the moves that have been added by users of the app.

### `README.md`
- This is the file you are currently reading, summarizing the main points of the app.

### `requirements.txt`
- This file simply prescribes the packages on which this app will depend.

### `styles.css`
- This file holds the CSS styling rules that are referenced in the other HTML files.

### `favicon.ico`
- This is the small little tab icon the app will show up with in the browser.

### `add.html`
- This file holds the HTML code for the "Add move" subpage on which one can add moves to the database. It references the global variables CATEGORIES and POSITIONS and uses their information to show the available categories and positions in the "Category" and "Position" drowdowns. After selecting those, one needs to provide a title and a YouTube video link to add a move to the database.

### `inbox.html`
- This file holds the HTML code for the "Inbox" subpage on which one can see all received messages from other users, including sender's and receiver's username, the message itself and the respective timestamp of the message.

### `index.html`
- This file holds the HTML code for the homepage on which one can see all the BJJ techniques in the database nicely listed in a table, including all relevant info like category, position, title, YouTube video link as well as a thumbnail preview. Once can filter the moves by category and/or position and also delete them from the database if desired.

### `layout.html`
- This file holds the overall structure for all our HTML subpages. It has certain jinja brackets in it that are referenced and extended by the code in the subpages. It holds the HTML header, main and footer infomation that keeps repeating on every page you visit within the project. Only the parts in the jinja extension brackets are being switched out to reflect the contenct of the respective page you are visiting at the moment.

### `login.html`
- This file holds the HTML code for the "Login" subpage on which one can find a small form for the user to enter their username, their password and a login button.

### `outbox.html`
- This file holds the HTML code for the "Outbox" subpage on which one can see all sent messages to other users, including sender's and receiver's username, the message itself and the respective timestamp of the message.

### `password.html`
- This file holds the HTML code for the "Change Password" subpage on which one can choose to set a new password for one's BJJBUDDY account.

### `register.html`
- This file holds the HTML code for the "Register" subpage on which one can register for an account on the BJJBUDDY app by entering a username, a password and password confirmation.

### `send.html`
- This file holds the HTML code for the "New Message" subpage on which one can send a message to other users. One needs to enter one's own user name, an (existing!) user's username as a recipient as well as the message one wants to send. The message can then be sent by a click on the send button at the bottom of the page. This means that at the moment, the messages sent are not yet being hashed but this could be done very easily in the future (just like with the passwords at register). As of now, the person operating the database could read all communications between all users very easily, which is of course not great.

---

Thank you for reading.