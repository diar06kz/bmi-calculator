const express = require("express");
const path = require("path");

const app = express();
const PORT = 3000;

app.use(express.urlencoded({ extended: true }));
app.use(express.static(path.join(__dirname, "public")));

app.get("/", (req, res) => {
  res.sendFile(path.join(__dirname, "views", "index.html"));
});

function getBmiInfo(bmi) {
  if (bmi < 18.5) return { category: "Underweight", className: "underweight" };
  if (bmi < 24.9) return { category: "Normal weight", className: "normal" };
  if (bmi < 29.9) return { category: "Overweight", className: "overweight" };
  return { category: "Obese", className: "obese" };
}

app.post("/calculate-bmi", (req, res) => {
  const weight = parseFloat(req.body.weight);
  const height = parseFloat(req.body.height);

  if (!Number.isFinite(weight) || !Number.isFinite(height) || weight <= 0 || height <= 0) {
    return res.status(400).send(`
      <html>
        <head>
          <title>BMI Result</title>
          <link rel="stylesheet" href="/styles.css" />
        </head>
        <body class="page">
          <div class="card">
            <h1>BMI Calculator</h1>
            <p class="error">Invalid input. Weight and height must be positive numbers.</p>
            <a class="btn" href="/">Go back</a>
          </div>
        </body>
      </html>
    `);
  }

  const bmi = weight / (height * height);
  const bmiRounded = bmi.toFixed(2);
  const info = getBmiInfo(bmi);

  return res.send(`
    <html>
      <head>
        <title>BMI Result</title>
        <link rel="stylesheet" href="/styles.css" />
      </head>
      <body class="page">
        <div class="card">
          <h1>BMI Calculator</h1>

          <div class="result ${info.className}">
            <div class="result-title">Your BMI:</div>
            <div class="result-value">${bmiRounded}</div>
            <div class="result-category">${info.category}</div>
          </div>

          <a class="btn" href="/">Calculate again</a>
        </div>
      </body>
    </html>
  `);
});

app.listen(PORT, () => {
  console.log(`✅ Server running: http://localhost:${PORT}`);
});
