#  TOPSIS Web Application

A Flask-based web application that implements the **TOPSIS (Technique for Order Preference by Similarity to Ideal Solution)** method to rank alternatives based on multiple criteria.

---

##  Features

* Upload CSV file containing alternatives and criteria
*  Input custom weights and impacts (+ / -)
*  Automatically computes TOPSIS score and ranking
*  Sends result CSV directly to your email
*  Simple and user-friendly interface

---

##  Live Access

You can access the application here:

👉 **[Click to Open Web App](https://topsis-102303466.onrender.com/)**

---

##  Application Preview
![App Screenshot](Screenshots/ss1.png)

###  Input Page

* Upload CSV file
* Enter weights (comma-separated)
* Enter impacts (+ or -)
* Provide email

### 📌Output

* Ranked results based on TOPSIS
* CSV file sent to your email

---

##  Sample Input Format

| Model | Price | Battery | Camera |
| ----- | ----- | ------- | ------ |
| A     | 25000 | 4000    | 12     |
| B     | 30000 | 4500    | 16     |

* Weights: `1,1,1`
* Impacts: `-,+,+`

---

##  Tech Stack

* Python
* Flask
* Pandas
* NumPy
* SMTP (Email Integration)

---
