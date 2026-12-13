const express = require('express');
const route = express.Router();

route.get("/", (req, res) => {
    res.send("this is user route")
})

route.get("/:id", (req, res) => {
    const { id } = req.params
    
    return res.status(200).json({message:`User with ${id} created!`})
})


module.exports = route;