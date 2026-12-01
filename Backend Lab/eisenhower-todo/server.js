const express = require("express");
const { MongoClient, ObjectId } = require("mongodb");

const app = express();
const PORT = 3000;

const mongoURL = "mongodb://127.0.0.1:27017";
const client = new MongoClient(mongoURL);
let tasksCollection;

app.set("view engine", "ejs");
app.use(express.urlencoded({ extended: true }));
app.use(express.static("public"));

async function connectDB() {
    await client.connect();
    const database = client.db("todo_lab");
    tasksCollection = database.collection("tasks");
    console.log("Connected to MongoDB");
}

app.get("/", async (req, res) => {
    try {
        const tasks = await tasksCollection.find().toArray();
        res.render("index", { tasks });
    } catch (error) {
        console.error(error);
        res.status(500).send("Error retrieving tasks");
    }
});

app.get("/tasks/new", (req, res) => {
    res.render("new");
});

app.post("/tasks", async (req, res) => {
    try {
        const { title, description } = req.body;

        if (!title || !title.trim()) {
            return res.status(400).send("Title is required");
        }

        await tasksCollection.insertOne({
            title: title.trim(),
            description: description ? description.trim() : "",
            isUrgent: !!req.body.isUrgent,
            isImportant: !!req.body.isImportant,
            createdAt: new Date()
        });

        res.redirect("/");
    } catch (error) {
        console.error(error);
        res.status(500).send("Error adding task");
    }
});

app.post("/tasks/:id/delete", async (req, res) => {
    try {
        await tasksCollection.deleteOne({
            _id: new ObjectId(req.params.id)
        });
        res.redirect("/");
    } catch (error) {
        console.error(error);
        res.status(400).send("Invalid task ID");
    }
});

connectDB()
    .then(() => {
        app.listen(PORT, () => {
            console.log(`Server running on http://localhost:${PORT}`);
        });
    })
    .catch(error => console.error("MongoDB connection error:", error));
