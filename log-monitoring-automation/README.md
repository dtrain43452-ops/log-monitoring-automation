# Automated Log File Monitoring and Alert System

This project is a Python-based log monitoring tool designed to automatically scan system logs, detect suspicious activity, and send alerts when potential security issues occur. It is suitable for learning security automation concepts such as pattern detection, event logging, alerting, and scheduled scanning.

---

## 📌 Features
- Real-time or periodic log monitoring
- Detects suspicious patterns (e.g., failed logins)
- Configurable log locations
- Alerting via console (email/SMS optional extension)
- Simple configuration file (JSON-based)
- Full documentation and clean code

---

## 📦 Installation Instructions

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/log-monitoring-automation.git
cd log-monitoring-automation
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run

### Basic Run:
```bash
python src/log_monitor.py
```

### Run with a custom configuration:
```bash
python src/log_monitor.py --config src/config.json
```

---

## ⚙️ Configuration File (config.json)

Example:

```json
{
    "log_path": "logs/sample.log",
    "failed_login_pattern": "Failed password",
    "alert_threshold": 5
}
```

---

## 📄 Example Output
```
[INFO] Monitoring started...
[ALERT] 6 failed login attempts detected!
```

---

## 🧩 Dependencies Used
- `re`
- `json`
- `logging`
- `argparse`
- `time`
- `os`

---

## ⚠️ Disclaimer
Do **NOT** use real system logs or real credentials in this repository.

---
