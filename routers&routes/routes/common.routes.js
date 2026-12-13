const express = require('express');
const app = express();

app.get("/", (req, res) => {
    res.send("Hello World!")
})

app.get("/api", (req, res) => {
    res.json({ message: "Hello from the API!" })
})

app.get('/api/:id', (req, res) => {
    const { id } = req.params
    return res.status(200).json({message:`User with ${id} created!`})
})

app.route('/api/users')
    .get((req, res) => {
        res.status(200).json({message:"All Users data!"})
    })
    .post((req, res) => {
        res.status(201).json({message:"User created!"})
    })
    .patch((req, res) => {
        res.status(204).json({message:"User updated!"})
    })
    .delete((req, res) => {
        res.status(204).json({message:"User deleted!"})
    })

app.route("/users")
    .get((req, res) => {
        res.send("Get all users");
    })
    .post((req, res) => {
        res.send("Create a user");
    });

app.route("/users/:id")
    .get((req, res) => {
        res.send("Get a specific user");
    })
    .patch((req, res) => {
        res.send("Update a user");
    })
    .delete((req, res) => {
        res.send("Delete a user");
    });

module.exports = app;