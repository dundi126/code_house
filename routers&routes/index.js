const express = require('express');
const app = express();
const port = process.env.PORT || 3000;

const userRoutes = require('./routes/user.routes');
const commonRoutes = require('./routes/common.routes');

app.set(express.json());

app.use("/api/users", userRoutes);
app.use("/api", commonRoutes);


const cb0 = function (req, res, next) {
  console.log('CB0');
  next();
};

const cb1 = function (req, res, next) {
  console.log('CB1');
  next();
};

app.get(
  '/example/d',
  [cb0, cb1],
  (req, res, next) => {
    console.log('the response will be sent by the next function ...');
    next();
  },
  (req, res) => {
    res.send('Hello from D!');
  }
);


app.listen(port, () => { 
    console.log(`Server is listening on ${port}`)
})
