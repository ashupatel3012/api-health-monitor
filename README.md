# 🔍 API Health Monitor

A lightweight Python tool that automatically monitors API endpoints, logs response times, detects failures, and sends alerts — built for support and operations teams who need real-time visibility into API health.

---

## 🧩 Problem It Solves

In application support, many issues stem from degraded or failed third-party API calls. This tool continuously polls a list of API endpoints, logs their status, flags anomalies, and generates a simple health report — helping support engineers proactively catch issues before users report them.

---

## ✨ Features

- ✅ Monitor multiple API endpoints simultaneously
- ⏱️ Track response time and flag slow responses (configurable threshold)
- 🔴 Detect failures (4xx / 5xx / timeouts) and log them
- 📄 Generate a daily health summary report (JSON + readable text)
- 🔔 Console alert when any endpoint fails or is degraded
- 🔁 Configurable polling interval

---

## 🗂️ Project Structure

```
api-health-monitor/
│
├── monitor.py          # Core monitoring script
├── config.json         # Endpoint configuration
├── logger.py           # Logging utility
├── report.py           # Report generator
├── requirements.txt    # Dependencies
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- pip

### Installation

```bash
git clone https://github.com/ashupatel3012/api-health-monitor.git
cd api-health-monitor
pip install -r requirements.txt
```

### Configuration

Edit `config.json` to define your endpoints:

```json
{
  "endpoints": [
    {
      "name": "User Auth API",
      "url": "https://api.example.com/auth/status",
      "method": "GET",
      "expected_status": 200,
      "timeout_seconds": 5
    },
    {
      "name": "Payment Service",
      "url": "https://api.example.com/payments/health",
      "method": "GET",
      "expected_status": 200,
      "timeout_seconds": 5
    }
  ],
  "poll_interval_seconds": 60,
  "slow_response_threshold_ms": 1000
}
```

### Run

```bash
python monitor.py
```

---

## 📸 Sample Output

```
[2024-11-01 09:00:01] ✅  User Auth API          | 200 OK  | 243ms
[2024-11-01 09:00:01] ✅  Payment Service         | 200 OK  | 187ms
[2024-11-01 09:01:01] ⚠️  User Auth API          | 200 OK  | 1342ms  [SLOW RESPONSE]
[2024-11-01 09:02:01] ❌  Payment Service         | 503     | FAILED — Alert triggered
```

---

## 📊 Sample Health Report (JSON)

```json
{
  "report_date": "2024-11-01",
  "total_checks": 120,
  "endpoints": [
    {
      "name": "User Auth API",
      "uptime_percent": 99.2,
      "avg_response_ms": 310,
      "failures": 1
    },
    {
      "name": "Payment Service",
      "uptime_percent": 97.5,
      "avg_response_ms": 280,
      "failures": 3
    }
  ]
}
```

---

## 🛠️ Tech Stack

- **Python** — Core language
- **requests** — HTTP calls
- **json** — Config and reporting
- **logging** — Structured log output
- **datetime** — Timestamping and scheduling

---

## 💡 Use Cases

- Proactively monitor third-party API integrations
- Catch degraded service before it becomes a P1 ticket
- Build a historical record of API reliability for escalation evidence
- Share daily health summaries with your team or manager

---

## 📜 License

MIT License — free to use and adapt.
