# 🍪 Cookie Clicker Bot  

A simple Python automation script that plays **Cookie Clicker** using Selenium.  
It continuously clicks the big cookie and automatically buys upgrades when available.  

---

## 📌 Features  
- Auto-clicks the big cookie  
- Automatically purchases upgrades/buildings when affordable  
- Uses Selenium for browser automation  
- Keeps running endlessly  

---

## 🚀 How It Works  
1. Launches Cookie Clicker in Chrome via Selenium  
2. Selects **English language** automatically  
3. Clicks the cookie repeatedly  
4. Every 5 seconds, checks for available upgrades and buys the most expensive one  

---

## 🛠️ Requirements  
- Python 3.8+  
- Google Chrome  
- ChromeDriver (must match your Chrome version)  
- Install dependencies:  
  ```bash
  pip install selenium
