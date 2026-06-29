# 🛡️ CyberShield

## Overview

SIEM Dashboard is a simple cybersecurity project developed using Python and Flask. It analyzes authentication log files, detects failed login attempts, identifies high-risk IP addresses, and displays security statistics through a web dashboard.

---

## Features

* Upload authentication log files
* View total log entries
* Count failed login attempts
* Count successful logins
* Detect high-risk IP addresses
* Interactive dashboard
* Login statistics pie chart

---

## Technologies Used

* Python
* Flask
* Plotly
* HTML
* CSS

---

## Project Structure

```
SIEM-Dashboard/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── logs/
│   └── auth.log
│
└── templates/
    └── index.html
```

---

## Installation

1. Clone the repository

```
git clone https://github.com/your-username/SIEM-Dashboard.git
```

2. Install dependencies

```
pip install -r requirements.txt
```

3. Run the application

```
python app.py
```

4. Open your browser

```
http://127.0.0.1:5000
```

---

## Future Improvements

* PDF Security Report
* Search Logs
* Bar Charts
* Dark Theme
* Database Integration

---
