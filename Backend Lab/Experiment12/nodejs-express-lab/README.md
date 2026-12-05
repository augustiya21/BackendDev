# Experiment 12A – Node.js, Express.js and EJS

## Aim

To understand backend web development using **Node.js, Express.js, and EJS** by creating an Express server that handles different HTTP routes, request parameters, query parameters, POST requests, status codes, JSON data, and dynamic webpages.

---

## Technologies Used

- Node.js
- Express.js
- EJS
- JavaScript
- HTML
- CSS
- Nodemon
- Web Browser / Postman

---

## Project Structure

```text
nodejs-express-lab/
│
├── app.js
├── script.js
├── package.json
├── package-lock.json
├── README.md
│
└── views/
    ├── home.ejs
    ├── users.ejs
    └── profile.ejs
```

### Files

- `app.js` – Main Express server containing all routes and backend logic.
- `script.js` – Basic Node.js program demonstrating JavaScript execution.
- `package.json` – Contains project information, dependencies, and npm scripts.
- `package-lock.json` – Stores the exact versions of installed packages.
- `views/home.ejs` – Dynamic EJS home page.
- `views/users.ejs` – Displays multiple users in a table.
- `views/profile.ejs` – Displays an individual user profile.
- `README.md` – Documentation for the experiment.

---

# Part 1 – Setting Up the Node.js Project

## Step 1 – Create the Project Folder

Create a folder named:

```text
nodejs-express-lab
```

Open this folder in VS Code.

---

## Step 2 – Initialize the Node.js Project

Open the terminal inside the project folder and run:

```bash
npm init -y
```

This creates:

```text
package.json
```

The `package.json` file stores information about the Node.js project and its dependencies.

---

## Step 3 – Install Express and EJS

Run:

```bash
npm install express ejs
```

This installs:

- `express` – Used to create the backend web server.
- `ejs` – Used to generate dynamic HTML pages.

---

## Step 4 – Install Nodemon

Install Nodemon as a development dependency:

```bash
npm install --save-dev nodemon
```

Nodemon automatically restarts the server whenever changes are made to the source code.

---

## Step 5 – Configure `package.json`

Add the following scripts:

```json
"scripts": {
    "start": "node app.js",
    "dev": "nodemon app.js"
}
```

The important dependencies used in this experiment are:

```json
"dependencies": {
    "ejs": "^3.1.9",
    "express": "^4.18.2"
}
```

and:

```json
"devDependencies": {
    "nodemon": "^3.0.1"
}
```

Now the application can be started normally using:

```bash
npm start
```

or in development mode using:

```bash
npm run dev
```

---

# Part 2 – Basic Node.js Program

## Step 6 – Create `script.js`

Create:

```text
script.js
```

Add:

```javascript
console.log("Hello from Node.js!");

const name = "Student";
const course = "Backend Development";

console.log(`Welcome ${name} to ${course}`);

const numbers = [1, 2, 3, 4, 5];
const sum = numbers.reduce((acc, num) => acc + num, 0);

console.log(`Sum of numbers: ${sum}`);
```

Run the program using:

```bash
node script.js
```

Expected output:

```text
Hello from Node.js!
Welcome Student to Backend Development
Sum of numbers: 15
```

This demonstrates that JavaScript can be executed outside the browser using the **Node.js runtime environment**.

The program also uses `reduce()` to calculate the sum of all elements in an array.

---

# Part 3 – Creating the Express Server

## Step 7 – Import Express

Create:

```text
app.js
```

Add:

```javascript
const express = require('express');
const app = express();
const PORT = 3000;
```

Here:

```javascript
require('express')
```

imports the Express package.

```javascript
express()
```

creates an Express application.

The server will run on:

```text
Port 3000
```

---

# Part 4 – Adding Middleware

## Step 8 – Add Request Body Middleware

Add:

```javascript
app.use(express.json());
app.use(express.urlencoded({ extended: true }));
```

### `express.json()`

```javascript
app.use(express.json());
```

allows Express to read JSON request bodies.

For example:

```json
{
    "email": "test@example.com",
    "password": "password123"
}
```

can then be accessed through:

```javascript
req.body
```

### `express.urlencoded()`

```javascript
app.use(express.urlencoded({ extended: true }));
```

allows Express to process URL-encoded form data.

These middleware functions are important for POST requests.

---

# Part 5 – Configuring EJS

## Step 9 – Set EJS as the View Engine

Add:

```javascript
app.set('view engine', 'ejs');
app.set('views', './views');
```

The first statement tells Express to use **EJS as its template engine**.

The second statement tells Express that the templates are stored inside:

```text
views/
```

Create the folder:

```text
views
```

Inside it create:

```text
home.ejs
users.ejs
profile.ejs
```

---

# Part 6 – Creating Basic GET Routes

## Step 10 – Create the Root Route

Add:

```javascript
app.get('/', (req, res) => {
    res.send('Welcome to my Express Server!');
});
```

Open:

```text
http://localhost:3000/
```

Expected response:

```text
Welcome to my Express Server!
```

### Route Structure

An Express route generally follows:

```javascript
app.METHOD(PATH, HANDLER);
```

For example:

```javascript
app.get('/', (req, res) => {
    // response
});
```

Here:

- `GET` is the HTTP method.
- `/` is the route.
- `req` represents the request.
- `res` represents the response.

---

## Step 11 – Return Plain Text

Create:

```javascript
app.get('/text', (req, res) => {
    res.send('This is plain text response');
});
```

Open:

```text
http://localhost:3000/text
```

Expected response:

```text
This is plain text response
```

---

## Step 12 – Return HTML

Create:

```javascript
app.get('/html', (req, res) => {
    res.send('<h1>HTML Response</h1><p>This is HTML content</p>');
});
```

Open:

```text
http://localhost:3000/html
```

The browser interprets the response as HTML and displays a heading and paragraph.

---

## Step 13 – Return JSON

Create:

```javascript
app.get('/json', (req, res) => {
    res.json({
        message: 'This is JSON response',
        status: 'success',
        data: {
            name: 'Student',
            course: 'Backend Development'
        }
    });
});
```

Open:

```text
http://localhost:3000/json
```

Expected response:

```json
{
    "message": "This is JSON response",
    "status": "success",
    "data": {
        "name": "Student",
        "course": "Backend Development"
    }
}
```

`res.json()` automatically sends the JavaScript object as a JSON response.

---

# Part 7 – Route Parameters

## Step 14 – Create a Dynamic User Route

Add:

```javascript
app.get('/user/:id', (req, res) => {

    const userId = req.params.id;

    res.json({
        message: 'User details',
        userId: userId
    });

});
```

The `:id` represents a **route parameter**.

For example, open:

```text
http://localhost:3000/user/101
```

Here:

```text
101
```

becomes the value of:

```javascript
req.params.id
```

Expected response:

```json
{
    "message": "User details",
    "userId": "101"
}
```

If we instead open:

```text
http://localhost:3000/user/500
```

then:

```javascript
req.params.id
```

will contain:

```text
500
```

---

# Part 8 – Query Parameters

## Step 15 – Create the Search Route

Add:

```javascript
app.get('/search', (req, res) => {

    const { q, page, limit } = req.query;

    res.json({
        searchQuery: q,
        page: page || 1,
        limit: limit || 10
    });

});
```

Test using:

```text
http://localhost:3000/search?q=node&page=2&limit=5
```

The query string is:

```text
?q=node&page=2&limit=5
```

Express stores these values inside:

```javascript
req.query
```

Therefore:

```text
q     = node
page  = 2
limit = 5
```

Expected response:

```json
{
    "searchQuery": "node",
    "page": "2",
    "limit": "5"
}
```

If `page` and `limit` are not supplied, the program uses:

```text
page = 1
limit = 10
```

because of:

```javascript
page: page || 1,
limit: limit || 10
```

---

# Part 9 – Calculator Using Query Parameters

## Step 16 – Create the Calculator Route

Add:

```javascript
app.get('/calculate', (req, res) => {

    const { num1, num2, operation } = req.query;

    const n1 = parseFloat(num1);
    const n2 = parseFloat(num2);

    let result;

    switch(operation) {

        case 'add':
            result = n1 + n2;
            break;

        case 'subtract':
            result = n1 - n2;
            break;

        case 'multiply':
            result = n1 * n2;
            break;

        case 'divide':
            result = n2 !== 0 ? n1 / n2 : 'Error';
            break;

        default:
            result = 'Invalid operation';
    }

    res.json({
        num1: n1,
        num2: n2,
        operation,
        result
    });

});
```

---

## Step 17 – Test Addition

Open:

```text
http://localhost:3000/calculate?num1=10&num2=5&operation=add
```

The server performs:

```text
10 + 5 = 15
```

Expected response:

```json
{
    "num1": 10,
    "num2": 5,
    "operation": "add",
    "result": 15
}
```

---

## Step 18 – Test Other Operations

### Subtraction

```text
http://localhost:3000/calculate?num1=10&num2=5&operation=subtract
```

Result:

```text
5
```

### Multiplication

```text
http://localhost:3000/calculate?num1=10&num2=5&operation=multiply
```

Result:

```text
50
```

### Division

```text
http://localhost:3000/calculate?num1=10&num2=5&operation=divide
```

Result:

```text
2
```

The application also checks division by zero:

```javascript
n2 !== 0 ? n1 / n2 : 'Error'
```

---

# Part 10 – Handling POST Requests

GET routes can easily be tested through a browser URL.

For POST routes, use an API testing application such as **Postman** or another REST client.

---

## Step 19 – Create the Registration Route

Add:

```javascript
app.post('/register', (req, res) => {

    const { username, email, password } = req.body;

    res.json({
        message: 'Registration successful',
        user: {
            username,
            email
        }
    });

});
```

The information sent by the client is obtained through:

```javascript
req.body
```

---

## Step 20 – Test Registration

Create a POST request to:

```text
http://localhost:3000/register
```

Set the body type to:

```text
raw → JSON
```

Send:

```json
{
    "username": "augustiya",
    "email": "augustiya@example.com",
    "password": "123456"
}
```

Expected response:

```json
{
    "message": "Registration successful",
    "user": {
        "username": "augustiya",
        "email": "augustiya@example.com"
    }
}
```

Notice that the response does not return the password.

The experiment only demonstrates request handling; it does not actually save the user to a database.

---

# Part 11 – Basic Login Validation

## Step 21 – Create the Login Route

Add:

```javascript
app.post('/login', (req, res) => {

    const { email, password } = req.body;

    if (
        email === 'test@example.com' &&
        password === 'password123'
    ) {

        res.json({
            success: true,
            message: 'Login successful',
            token: 'sample-jwt-token'
        });

    } else {

        res.status(401).json({
            success: false,
            message: 'Invalid credentials'
        });

    }

});
```

This experiment uses hard-coded credentials:

```text
Email:    test@example.com
Password: password123
```

---

## Step 22 – Test Successful Login

Send a POST request to:

```text
http://localhost:3000/login
```

with:

```json
{
    "email": "test@example.com",
    "password": "password123"
}
```

Expected response:

```json
{
    "success": true,
    "message": "Login successful",
    "token": "sample-jwt-token"
}
```

The token in this experiment is only a sample string:

```text
sample-jwt-token
```

It is not an actual generated JWT.

---

## Step 23 – Test Invalid Login

Send:

```json
{
    "email": "wrong@example.com",
    "password": "wrongpassword"
}
```

Expected response:

```json
{
    "success": false,
    "message": "Invalid credentials"
}
```

The server also sends the HTTP status:

```text
401 Unauthorized
```

using:

```javascript
res.status(401)
```

---

# Part 12 – Dynamic Pages Using EJS

EJS stands for **Embedded JavaScript**.

It allows JavaScript values received from the Express server to be inserted into HTML.

A commonly used EJS syntax is:

```ejs
<%= value %>
```

This outputs the value into the HTML page.

---

# Part 13 – Creating the Home EJS Page

## Step 24 – Create the `/home` Route

Add:

```javascript
app.get('/home', (req, res) => {

    res.render('home', {
        title: 'Home Page',
        heading: 'Welcome to EJS Templating',
        message: 'EJS makes it easy to generate dynamic HTML'
    });

});
```

Unlike:

```javascript
res.send()
```

the method:

```javascript
res.render()
```

renders an EJS template.

Express looks for:

```text
views/home.ejs
```

---

## Step 25 – Create `home.ejs`

Inside `views/home.ejs`, use:

```ejs
<title><%= title %></title>
```

to display the title sent by Express.

Similarly:

```ejs
<h1><%= heading %></h1>

<p><%= message %></p>
```

display the heading and message.

The page also displays the current time using:

```ejs
<%= new Date().toLocaleString() %>
```

Open:

```text
http://localhost:3000/home
```

The dynamic EJS page will be displayed.

---

# Part 14 – Displaying Multiple Users Using EJS

## Step 26 – Create the `/users` Route

Add:

```javascript
app.get('/users', (req, res) => {

    const users = [
        {
            id: 1,
            name: 'John Doe',
            email: 'john@example.com'
        },
        {
            id: 2,
            name: 'Jane Smith',
            email: 'jane@example.com'
        },
        {
            id: 3,
            name: 'Bob Johnson',
            email: 'bob@example.com'
        }
    ];

    res.render('users', { users });

});
```

The array is passed to the EJS template using:

```javascript
res.render('users', { users });
```

---

## Step 27 – Loop Through Users in EJS

Inside `users.ejs`, use:

```ejs
<% users.forEach(function(user) { %>

    <tr>
        <td><%= user.id %></td>
        <td><%= user.name %></td>
        <td><%= user.email %></td>
    </tr>

<% }); %>
```

The loop creates one table row for every user.

Open:

```text
http://localhost:3000/users
```

The browser displays a table containing:

```text
ID    Name          Email

1     John Doe      john@example.com
2     Jane Smith    jane@example.com
3     Bob Johnson   bob@example.com
```

---

## Step 28 – Handle an Empty User List

The EJS file also contains:

```ejs
<% if (users.length === 0) { %>

    <p>No users found.</p>

<% } %>
```

This demonstrates conditional rendering.

If the `users` array is empty, the page displays:

```text
No users found.
```

---

# Part 15 – Dynamic User Profile

## Step 29 – Create the Profile Route

Add:

```javascript
app.get('/profile/:id', (req, res) => {

    const user = {
        id: req.params.id,
        name: 'John Doe',
        email: 'john@example.com',
        age: 25,
        city: 'New York'
    };

    res.render('profile', { user });

});
```

This route combines:

- Route parameters
- JavaScript objects
- EJS rendering

For example:

```text
http://localhost:3000/profile/1
```

sets:

```javascript
req.params.id
```

to:

```text
1
```

The `user` object is then passed to:

```text
profile.ejs
```

---

## Step 30 – Display Profile Information

Inside `profile.ejs`:

```ejs
<p>
    <span class="label">Name:</span>
    <%= user.name %>
</p>

<p>
    <span class="label">Email:</span>
    <%= user.email %>
</p>

<p>
    <span class="label">Age:</span>
    <%= user.age %>
</p>

<p>
    <span class="label">City:</span>
    <%= user.city %>
</p>
```

Open:

```text
http://localhost:3000/profile/1
```

The browser displays the user's profile information.

In this experiment, the displayed name, email, age, and city are hard-coded. The route ID is received through the URL but is not used to retrieve a real user from a database.

---

# Part 16 – Start the Express Server

## Step 31 – Add `app.listen()`

At the end of `app.js`, add:

```javascript
app.listen(PORT, () => {

    console.log(`Server running on http://localhost:${PORT}`);

});
```

`app.listen()` starts the Express server and makes it listen for incoming requests.

---

# Running the Complete Experiment

## Step 32 – Install Dependencies

If the project already contains `package.json`, open the project directory and run:

```bash
npm install
```

This installs all packages listed in `package.json`.

---

## Step 33 – Start Normally

Run:

```bash
npm start
```

This executes:

```bash
node app.js
```

The terminal should display:

```text
Server running on http://localhost:3000
```

---

## Step 34 – Start Using Nodemon

During development, run:

```bash
npm run dev
```

This executes:

```bash
nodemon app.js
```

Now the server automatically restarts whenever `app.js` is modified.

---

# Testing the Routes

After starting the server, test the following routes.

| Method | Route | Purpose |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/text` | Plain text response |
| GET | `/html` | HTML response |
| GET | `/json` | JSON response |
| GET | `/user/:id` | Route parameter |
| GET | `/search` | Query parameters |
| GET | `/calculate` | Arithmetic operations |
| POST | `/register` | Registration request |
| POST | `/login` | Login validation |
| GET | `/home` | Dynamic EJS home page |
| GET | `/users` | EJS users table |
| GET | `/profile/:id` | EJS user profile |

---

# Request Flow

A basic Express request follows this flow:

```text
Client / Browser
       ↓
HTTP Request
       ↓
Express Server
       ↓
Matching Route
       ↓
Route Handler
       ↓
Process Request
       ↓
Send Response
       ↓
Client / Browser
```

For example:

```text
Browser
   ↓
GET /json
   ↓
Express finds app.get('/json')
   ↓
Route handler executes
   ↓
res.json(...)
   ↓
JSON returned to browser
```

---

# EJS Request Flow

For an EJS route:

```text
Browser requests /users
        ↓
Express executes /users route
        ↓
Creates users array
        ↓
res.render('users', { users })
        ↓
Express loads views/users.ejs
        ↓
EJS inserts dynamic data
        ↓
HTML is generated
        ↓
Browser displays webpage
```

---

# Important Concepts

## Node.js

Node.js is a JavaScript runtime that allows JavaScript to execute outside a web browser.

In this experiment it is used to execute:

```text
script.js
app.js
```

---

## Express.js

Express is a Node.js web framework used to create servers and APIs.

Example:

```javascript
const express = require('express');

const app = express();
```

---

## GET Request

GET is generally used to retrieve information.

Example:

```javascript
app.get('/json', ...)
```

---

## POST Request

POST is generally used to send data to the server.

Example:

```javascript
app.post('/register', ...)
```

---

## Route Parameters

Route parameters form part of the URL path.

Example:

```text
/user/101
```

Route:

```javascript
/user/:id
```

Access using:

```javascript
req.params.id
```

---

## Query Parameters

Query parameters appear after `?` in the URL.

Example:

```text
/search?q=node&page=2
```

Access using:

```javascript
req.query
```

---

## Request Body

POST data is available through:

```javascript
req.body
```

provided the appropriate middleware has been configured.

---

## Middleware

Middleware executes during the request-response cycle.

This experiment uses:

```javascript
app.use(express.json());
```

and:

```javascript
app.use(express.urlencoded({ extended: true }));
```

to parse incoming request bodies.

---

## HTTP Status Codes

The login route demonstrates:

```javascript
res.status(401)
```

`401` means:

```text
Unauthorized
```

Successful requests normally return HTTP status `200 OK` unless another status is specified.

---

## `res.send()`

Used to send text or HTML:

```javascript
res.send('Hello');
```

---

## `res.json()`

Used to send JSON:

```javascript
res.json({
    message: 'Success'
});
```

---

## `res.render()`

Used to render an EJS template:

```javascript
res.render('home', data);
```

---

## EJS

EJS allows JavaScript data to be embedded inside HTML.

Output a value:

```ejs
<%= value %>
```

Execute JavaScript logic without directly outputting it:

```ejs
<% code %>
```

For example:

```ejs
<% users.forEach(function(user) { %>

    <p><%= user.name %></p>

<% }); %>
```

---

# Important Point About Data Storage

This experiment does **not use a database**.

The users used by routes such as:

```text
/users
/profile/:id
```

are created directly inside `app.js`.

The `/register` route also does not permanently save the submitted user.

Similarly, the `/login` route checks against hard-coded credentials.

Therefore:

```text
Client Request
      ↓
Express Server
      ↓
Data processed in memory
      ↓
Response returned
```

There is no persistent database storage in this experiment.

---

# Learning Outcomes

After completing this experiment, we are able to:

- Understand how Node.js executes JavaScript outside the browser.
- Create a Node.js project using npm.
- Install and use Express.js.
- Create an Express web server.
- Understand HTTP GET and POST requests.
- Create multiple Express routes.
- Send text, HTML, and JSON responses.
- Use route parameters with `req.params`.
- Use query parameters with `req.query`.
- Receive POST request data using `req.body`.
- Configure JSON and URL-encoded middleware.
- Use HTTP status codes such as `401 Unauthorized`.
- Perform basic request validation.
- Understand the role of `package.json` and `package-lock.json`.
- Use Nodemon during development.
- Configure EJS as an Express view engine.
- Pass data from Express to EJS.
- Dynamically generate HTML using EJS.
- Use loops and conditions inside EJS templates.
- Understand the basic request-response cycle of a backend application.

---

# Conclusion

In this experiment, a backend web application was developed using **Node.js, Express.js, and EJS**.

Node.js was used as the JavaScript runtime, while Express.js was used to create the web server and define different GET and POST routes. The application demonstrated **plain text, HTML, and JSON responses**, along with **route parameters, query parameters, request bodies, arithmetic operations, registration handling, and basic login validation**.

EJS was configured as the template engine to generate dynamic webpages. Data was passed from Express routes to EJS templates to create a dynamic home page, user table, and profile page.

The experiment therefore demonstrates the basic flow of backend development:

```text
Client Request
      ↓
Node.js + Express
      ↓
Route Processing
      ↓
Data / EJS Rendering
      ↓
HTTP Response
      ↓
Client
```

This provides the foundation for developing larger backend applications and APIs using Node.js and Express.js.