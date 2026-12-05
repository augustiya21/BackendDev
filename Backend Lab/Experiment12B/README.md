# Experiment 12B – Cookies and Session Management using Express.js

## Aim

To understand and implement **cookies and session management in Express.js** by creating, retrieving, and deleting cookies, maintaining server-side session data, tracking user visits, and implementing a simple login and logout system.

---

## Technologies Used

- Node.js
- Express.js
- JavaScript
- `cookie-parser`
- `express-session`
- HTML Forms
- Web Browser

---

## Project Structure

```text
Experiment 12B/
│
├── package.json
├── package-lock.json
├── README.md
│
├── source/
│   ├── cookie-example.js
│   └── session-example.js
│
└── session-cookie-demo/
    └── server.js
```

### Files

- `cookie-example.js` – Demonstrates creating, retrieving, and deleting cookies.
- `session-example.js` – Demonstrates session creation, visit tracking, and session destruction.
- `server.js` – Combines cookies and sessions to implement a simple login/logout system.
- `package.json` – Contains the required Node.js dependencies.
- `package-lock.json` – Stores exact dependency versions.
- `README.md` – Contains experiment documentation.

---

# Part 1 – Project Setup

## Step 1 – Create the Project

Create a folder:

```text
Experiment 12B
```

Open it in VS Code.

---

## Step 2 – Initialize Node.js

Open the terminal and run:

```bash
npm init -y
```

This creates:

```text
package.json
```

which stores information about the Node.js project.

---

## Step 3 – Install Required Packages

Install Express, cookie-parser, and express-session:

```bash
npm install express cookie-parser express-session
```

The actual project uses the following dependencies:

```json
"dependencies": {
    "cookie-parser": "^1.4.7",
    "express": "^5.2.1",
    "express-session": "^1.19.0"
}
```

### Purpose of Each Package

**Express**

```text
express
```

is used to create the web server and routes.

**cookie-parser**

```text
cookie-parser
```

allows Express to easily read cookies sent by the browser.

**express-session**

```text
express-session
```

is used to create and maintain user sessions.

---

# Part 2 – Cookie Example

## Step 4 – Create the Cookie Example

Create:

```text
source/cookie-example.js
```

Import Express and cookie-parser:

```javascript
const express = require('express');
const cookieParser = require('cookie-parser');

const app = express();
```

---

## Step 5 – Configure Cookie Parser

Add:

```javascript
app.use(cookieParser());
```

This middleware reads cookies sent by the browser and makes them available through:

```javascript
req.cookies
```

---

## Step 6 – Create a Cookie

Create the `/set-cookie` route:

```javascript
app.get('/set-cookie', (req, res) => {

    res.cookie('username', 'JohnDoe', {
        maxAge: 900000
    });

    res.send('Cookie has been set');
});
```

The statement:

```javascript
res.cookie('username', 'JohnDoe', {
    maxAge: 900000
});
```

creates a cookie with:

```text
Cookie Name  : username
Cookie Value : JohnDoe
```

`maxAge` specifies how long the cookie should remain valid.

The value is measured in milliseconds:

```text
900000 ms = 15 minutes
```

---

## Step 7 – Retrieve the Cookie

Create:

```javascript
app.get('/get-cookie', (req, res) => {

    const user = req.cookies['username'];

    res.send(`Cookie Retrieved: ${user}`);
});
```

The cookie is retrieved using:

```javascript
req.cookies['username']
```

Because `cookie-parser` middleware has already processed the incoming cookies.

---

## Step 8 – Delete the Cookie

Create:

```javascript
app.get('/delete-cookie', (req, res) => {

    res.clearCookie('username');

    res.send('Cookie deleted');
});
```

The statement:

```javascript
res.clearCookie('username');
```

instructs the browser to remove the `username` cookie.

---

## Step 9 – Create the Home Route

Add:

```javascript
app.get('/', (req, res) => {

    res.send('Cookie Example Server is Running');

});
```

---

## Step 10 – Start the Cookie Server

Add:

```javascript
app.listen(3000, () => {

    console.log('Server running on http://localhost:3000');

});
```

The complete server runs on:

```text
http://localhost:3000
```

---

# Running the Cookie Example

Open the terminal inside the project folder and run:

```bash
node source/cookie-example.js
```

The terminal displays:

```text
Server running on http://localhost:3000
```

---

## Step 11 – Test the Cookie

First open:

```text
http://localhost:3000/
```

Expected response:

```text
Cookie Example Server is Running
```

Now open:

```text
http://localhost:3000/set-cookie
```

Expected response:

```text
Cookie has been set
```

The browser now stores:

```text
username = JohnDoe
```

---

## Step 12 – Retrieve the Cookie

Open:

```text
http://localhost:3000/get-cookie
```

Expected response:

```text
Cookie Retrieved: JohnDoe
```

The flow is:

```text
Browser
   ↓
Sends username cookie
   ↓
Express Server
   ↓
cookie-parser
   ↓
req.cookies
   ↓
username = JohnDoe
```

---

## Step 13 – Delete the Cookie

Open:

```text
http://localhost:3000/delete-cookie
```

Expected response:

```text
Cookie deleted
```

Now open:

```text
http://localhost:3000/get-cookie
```

Since the cookie has been removed, `username` will no longer contain `JohnDoe`.

---

# Part 3 – Session Example

Before running the session example, **stop the cookie server** using:

```text
Ctrl + C
```

This is necessary because both programs use:

```text
Port 3000
```

Only one of them can use the port at a time.

---

## Step 14 – Create the Session Example

Create:

```text
source/session-example.js
```

Import Express and express-session:

```javascript
const express = require('express');
const session = require('express-session');

const app = express();
```

---

## Step 15 – Configure Session Middleware

Add:

```javascript
app.use(session({
    secret: 'mysecretkey',
    resave: false,
    saveUninitialized: true
}));
```

This enables session management.

### `secret`

```javascript
secret: 'mysecretkey'
```

is used to sign the session ID cookie.

### `resave`

```javascript
resave: false
```

prevents the session from being saved again if it has not been modified.

### `saveUninitialized`

```javascript
saveUninitialized: true
```

allows a newly created session to be stored even before data is added to it.

---

# Part 4 – Tracking Visits Using Sessions

## Step 16 – Create the Home Route

Add:

```javascript
app.get('/', (req, res) => {

    if (req.session.views) {

        req.session.views++;

        res.send(
            `Welcome back! You visited ${req.session.views} times.`
        );

    } else {

        req.session.views = 1;

        res.send(
            'Welcome to the session demo. Refresh to count visits.'
        );
    }
});
```

The session object is available using:

```javascript
req.session
```

A custom value can be stored inside it:

```javascript
req.session.views = 1;
```

---

## Step 17 – Understand Visit Tracking

When the page is opened for the first time:

```javascript
req.session.views
```

does not exist.

Therefore:

```javascript
req.session.views = 1;
```

is executed.

The browser displays:

```text
Welcome to the session demo. Refresh to count visits.
```

When the same user refreshes the page:

```javascript
if (req.session.views)
```

becomes true.

The program executes:

```javascript
req.session.views++;
```

The visit count increases.

For example:

```text
First visit  → views = 1
Second visit → views = 2
Third visit  → views = 3
Fourth visit → views = 4
```

---

# Part 5 – Destroying a Session

## Step 18 – Create the Destroy Route

Add:

```javascript
app.get('/destroy', (req, res) => {

    req.session.destroy(err => {

        if (err) {
            return res.send('Error destroying session');
        }

        res.send('Session destroyed');
    });
});
```

The important statement is:

```javascript
req.session.destroy()
```

It destroys the current server-side session.

---

## Step 19 – Start the Session Server

Add:

```javascript
app.listen(3000, () => {

    console.log(
        'Server started on http://localhost:3000'
    );

});
```

Run:

```bash
node source/session-example.js
```

Expected terminal output:

```text
Server started on http://localhost:3000
```

---

## Step 20 – Test Visit Tracking

Open:

```text
http://localhost:3000/
```

Refresh the page several times.

The output changes to something similar to:

```text
Welcome back! You visited 2 times.
```

then:

```text
Welcome back! You visited 3 times.
```

and so on.

This demonstrates that the server remembers information belonging to the same user across multiple requests.

---

## Step 21 – Destroy the Session

Open:

```text
http://localhost:3000/destroy
```

Expected response:

```text
Session destroyed
```

Return to:

```text
http://localhost:3000/
```

A new session starts and the visit counter begins again.

---

# Part 6 – Combined Cookie and Session Login Demo

Stop the previous server using:

```text
Ctrl + C
```

The combined demo also uses:

```text
Port 3000
```

---

## Step 22 – Create the Combined Server

Create:

```text
session-cookie-demo/server.js
```

Import the required packages:

```javascript
const express = require('express');
const session = require('express-session');
const cookieParser = require('cookie-parser');

const app = express();
const PORT = 3000;
```

---

## Step 23 – Configure Middleware

Add:

```javascript
app.use(cookieParser());

app.use(express.urlencoded({
    extended: true
}));
```

`cookieParser()` allows the server to work with cookies.

`express.urlencoded()` allows Express to read HTML form data.

For example, if the form contains:

```html
<input
    type="text"
    name="username"
/>
```

the entered username can be accessed using:

```javascript
req.body.username
```

---

# Part 7 – Configure the Login Session

## Step 24 – Configure `express-session`

Add:

```javascript
app.use(session({
    secret: 'mysecretkey',
    resave: false,
    saveUninitialized: true,
    cookie: {
        maxAge: 60000
    }
}));
```

The session cookie is configured with:

```javascript
maxAge: 60000
```

Since the value is measured in milliseconds:

```text
60000 ms = 60 seconds = 1 minute
```

Therefore, the session cookie is configured to expire after approximately one minute.

---

# Part 8 – Create the Login Page

## Step 25 – Create the Home Route

Add:

```javascript
app.get('/', (req, res) => {

    if (req.session.username) {

        res.send(
            `Welcome back, ${req.session.username}! 
            <a href="/logout">Logout</a>`
        );

    } else {

        res.send(`
            <form action="/login" method="post">

                <input
                    type="text"
                    name="username"
                    placeholder="Enter username"
                />

                <button type="submit">
                    Login
                </button>

            </form>
        `);
    }
});
```

This route checks:

```javascript
req.session.username
```

If a username exists in the session, the user is considered logged in.

Otherwise, the login form is displayed.

---

# Part 9 – Login Using a Session

## Step 26 – Create the Login Route

Add:

```javascript
app.post('/login', (req, res) => {

    const { username } = req.body;

    req.session.username = username;

    res.cookie('theme', 'dark', {
        maxAge: 900000,
        httpOnly: true
    });

    res.redirect('/');
});
```

---

## Step 27 – Read the Username

The username entered in the form is retrieved using:

```javascript
const { username } = req.body;
```

For example, if the user enters:

```text
augustiya
```

then:

```javascript
username
```

contains:

```text
augustiya
```

---

## Step 28 – Store the Username in the Session

The username is stored using:

```javascript
req.session.username = username;
```

The server can now identify the user during future requests belonging to the same session.

For example:

```text
req.session.username = "augustiya"
```

---

# Part 10 – Create an Additional Cookie

## Step 29 – Create the Theme Cookie

After login, the program also executes:

```javascript
res.cookie('theme', 'dark', {
    maxAge: 900000,
    httpOnly: true
});
```

This creates:

```text
Cookie Name  : theme
Cookie Value : dark
```

The expiration is:

```text
900000 ms = 15 minutes
```

The option:

```javascript
httpOnly: true
```

means the cookie cannot normally be accessed using client-side JavaScript such as:

```javascript
document.cookie
```

This provides additional protection against some client-side attacks.

---

# Part 11 – Redirect After Login

After creating the session and cookie:

```javascript
res.redirect('/');
```

redirects the browser back to the home page.

Now:

```javascript
req.session.username
```

exists.

Therefore the home page displays:

```text
Welcome back, augustiya! Logout
```

instead of the login form.

---

# Part 12 – Logout

## Step 30 – Create the Logout Route

Add:

```javascript
app.get('/logout', (req, res) => {

    req.session.destroy(() => {

        res.clearCookie('connect.sid');

        res.redirect('/');

    });
});
```

The logout process performs three operations.

First:

```javascript
req.session.destroy()
```

destroys the server-side session.

Second:

```javascript
res.clearCookie('connect.sid');
```

removes the session ID cookie from the browser.

Finally:

```javascript
res.redirect('/');
```

returns the user to the home page.

---

# Part 13 – Understanding `connect.sid`

By default, `express-session` uses a cookie called:

```text
connect.sid
```

The browser stores this cookie.

The cookie contains the session identifier rather than all the actual session data.

Conceptually:

```text
Browser
   │
   │ connect.sid
   ↓
Express Server
   │
   │ Finds matching session
   ↓
req.session
   │
   └── username = "augustiya"
```

This is an important difference between cookies and sessions.

---

# Part 14 – Run the Combined Demo

## Step 31 – Start the Server

From the main Experiment 12B folder, run:

```bash
node session-cookie-demo/server.js
```

Expected terminal output:

```text
Server running at http://localhost:3000
```

---

## Step 32 – Open the Application

Open:

```text
http://localhost:3000/
```

Initially, a login form appears:

```text
Enter username     Login
```

---

## Step 33 – Login

Enter a username such as:

```text
augustiya
```

and click:

```text
Login
```

The browser sends:

```text
POST /login
```

The server stores:

```javascript
req.session.username = "augustiya"
```

and creates:

```text
theme = dark
```

The browser is redirected to `/`.

The page now displays:

```text
Welcome back, augustiya! Logout
```

---

## Step 34 – Logout

Click:

```text
Logout
```

The browser sends:

```text
GET /logout
```

The server:

```text
Destroys session
      ↓
Clears connect.sid
      ↓
Redirects to /
```

The login form appears again.

---

# Complete Login Flow

```text
User opens /
      ↓
No username in session
      ↓
Login form displayed
      ↓
User enters username
      ↓
POST /login
      ↓
req.body.username
      ↓
Username stored in req.session
      ↓
theme cookie created
      ↓
Redirect to /
      ↓
Session username exists
      ↓
Welcome message displayed
```

---

# Complete Logout Flow

```text
User clicks Logout
      ↓
GET /logout
      ↓
req.session.destroy()
      ↓
Server-side session destroyed
      ↓
connect.sid cleared
      ↓
Redirect to /
      ↓
Login form displayed
```

---

# Cookie vs Session

| Cookies | Sessions |
|---|---|
| Cookie information is stored in the browser | Session data is maintained on the server side |
| Sent with relevant HTTP requests | Associated with the user through a session ID |
| Can have an expiration time | Can expire or be explicitly destroyed |
| Accessed using `req.cookies` when using cookie-parser | Accessed using `req.session` |
| Created using `res.cookie()` | Created using `express-session` |
| Deleted using `res.clearCookie()` | Destroyed using `req.session.destroy()` |

In this experiment, `express-session` also uses a browser cookie (`connect.sid`) to identify which server-side session belongs to the browser.

---

# Important Routes

## Cookie Example

| Method | Route | Purpose |
|---|---|---|
| GET | `/` | Confirms cookie server is running |
| GET | `/set-cookie` | Creates the username cookie |
| GET | `/get-cookie` | Retrieves the username cookie |
| GET | `/delete-cookie` | Deletes the username cookie |

---

## Session Example

| Method | Route | Purpose |
|---|---|---|
| GET | `/` | Creates session and tracks visits |
| GET | `/destroy` | Destroys the current session |

---

## Combined Login Demo

| Method | Route | Purpose |
|---|---|---|
| GET | `/` | Shows login form or welcome message |
| POST | `/login` | Stores username in session and creates theme cookie |
| GET | `/logout` | Destroys session and logs the user out |

---

# Important Commands

## Install Dependencies

```bash
npm install
```

or, when creating the project from scratch:

```bash
npm install express cookie-parser express-session
```

---

## Run Cookie Example

```bash
node source/cookie-example.js
```

---

## Run Session Example

```bash
node source/session-example.js
```

---

## Run Login/Logout Demo

```bash
node session-cookie-demo/server.js
```

---

# Important Note About Port 3000

All three programs use:

```text
localhost:3000
```

Therefore, **do not run all three servers at the same time**.

Before starting another example, stop the currently running server using:

```text
Ctrl + C
```

Then run the next JavaScript file.

Otherwise, Node.js may display an error similar to:

```text
EADDRINUSE
```

because port `3000` is already being used.

---

# Important Concepts

## Cookies

Cookies are small pieces of information stored by the browser and sent back with relevant HTTP requests.

Create a cookie:

```javascript
res.cookie('username', 'JohnDoe');
```

Read a cookie:

```javascript
req.cookies['username'];
```

Delete a cookie:

```javascript
res.clearCookie('username');
```

---

## `cookie-parser`

Configure:

```javascript
app.use(cookieParser());
```

It parses cookies from incoming requests and makes them available through:

```javascript
req.cookies
```

---

## Sessions

Sessions allow the server to maintain information about a user across multiple HTTP requests.

Configure:

```javascript
app.use(session({
    secret: 'mysecretkey',
    resave: false,
    saveUninitialized: true
}));
```

Store information:

```javascript
req.session.username = username;
```

Retrieve information:

```javascript
req.session.username
```

Destroy the session:

```javascript
req.session.destroy();
```

---

## Session ID

The browser needs a way to tell the server which session belongs to it.

`express-session` uses the:

```text
connect.sid
```

cookie for this purpose.

The browser sends the session ID and the server uses it to identify the corresponding session.

---

## `maxAge`

`maxAge` determines how long a cookie remains valid.

Example:

```javascript
maxAge: 60000
```

means approximately:

```text
1 minute
```

while:

```javascript
maxAge: 900000
```

means:

```text
15 minutes
```

---

## `httpOnly`

The theme cookie uses:

```javascript
httpOnly: true
```

This prevents normal client-side JavaScript from directly accessing that cookie.

---

## Form Data

The login form sends data using:

```html
<form action="/login" method="post">
```

Express processes the form using:

```javascript
app.use(express.urlencoded({
    extended: true
}));
```

The submitted values are then available through:

```javascript
req.body
```

---

## Redirects

After login and logout, the application uses:

```javascript
res.redirect('/');
```

This instructs the browser to make another request to the `/` route.

---

# Learning Outcomes

After completing this experiment, we are able to:

- Understand why state management is required in HTTP applications.
- Understand the purpose of browser cookies.
- Create cookies using `res.cookie()`.
- Retrieve cookies using `req.cookies`.
- Delete cookies using `res.clearCookie()`.
- Configure cookie expiration using `maxAge`.
- Use `cookie-parser` middleware.
- Understand the purpose of sessions.
- Configure `express-session`.
- Store data using `req.session`.
- Maintain data across multiple HTTP requests.
- Track page visits using sessions.
- Destroy sessions using `req.session.destroy()`.
- Understand the purpose of the `connect.sid` cookie.
- Process HTML form data using `express.urlencoded()`.
- Maintain login state using sessions.
- Implement a simple login/logout workflow.
- Create additional cookies after login.
- Use `httpOnly` cookies.
- Redirect users using `res.redirect()`.
- Understand the relationship between cookies and server-side sessions.

---

# Conclusion

In this experiment, **cookies and sessions were implemented using Node.js and Express.js** to understand how web applications maintain state across multiple HTTP requests.

The cookie example demonstrated how to **create, retrieve, and delete browser cookies** using `cookie-parser`.

The session example demonstrated how `express-session` can maintain **server-side user-specific information**, such as the number of times a user visits a page.

Finally, cookies and sessions were combined to create a simple **login and logout application**. The username was stored in the session, a `theme` cookie was created after login, and the session was destroyed during logout.

The overall login flow is:

```text
Browser
   ↓
Login Form
   ↓
POST /login
   ↓
Express Server
   ↓
Username stored in session
   ↓
Session ID stored in connect.sid cookie
   ↓
User remains logged in across requests
   ↓
GET /logout
   ↓
Session destroyed
   ↓
User logged out
```

This experiment demonstrates the fundamental concepts behind **state management, sessions, cookies, and basic authentication workflows in backend web applications**.