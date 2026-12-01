# Eisenhower Todo

Backend Development Lab Examination project.

## Technology
- Node.js
- Express.js
- EJS
- MongoDB Node.js Driver

## MongoDB
URL: mongodb://127.0.0.1:27017
Database: todo_lab
Collection: tasks

## Run
npm install
node server.js

Open http://localhost:3000

## Routes
GET /
GET /tasks/new
POST /tasks
POST /tasks/:id/delete

## Matrix
Do: Urgent + Important
Schedule: Not Urgent + Important
Delegate: Urgent + Not Important
Eliminate: Not Urgent + Not Important
