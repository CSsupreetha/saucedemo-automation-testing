# 🤖 Selenium Automation Project – SauceDemo

## 📌 Overview
This project automates key e-commerce flows on [SauceDemo](https://www.saucedemo.com/) using **Selenium WebDriver (Python)** and **Pytest**.  
The project follows **Page Object Model (POM)** for better structure and maintainability.

---

## 🧪 Test Cases Automated
1. Login with valid credentials
2. Add product to cart
3. Checkout and place an order

---

## 📂 Project Structure
- **pages/** – Page Object classes for Login, Inventory, Cart, Checkout
- **tests/** – Pytest scripts for each flow
- **conftest.py** – Common setup/teardown
- **requirements.txt** – Python dependencies

---

## ⚙️ Tools & Libraries
- Python 3.x
- Selenium WebDriver
- Pytest
- ChromeDriver

---

## ▶️ How to Run
1. Clone repo:  
   `git clone https://github.com/yourusername/saucedemo_automation.git`
2. Install dependencies:  
   `pip install -r requirements.txt`
3. Run tests:  
   `pytest -v`

---

## 📈 Outcome
This automation suite validates SauceDemo’s core shopping workflows and can be extended for regression and UI testing.
