# E-Commerce Price Tracker

Tracks product prices from e-commerce sites and sends email alerts when prices drop below your target.

## Features
- Monitors multiple products simultaneously
- Email notifications via SMTP
- Stores price history in CSV
- Runs on a schedule (cron/Task Scheduler)

## Tech Stack
Python 3.10+, BeautifulSoup4, smtplib, pandas

## Usage
```bash
pip install -r requirements.txt
python tracker.py --url "product_url" --target 49.99 --email you@email.com
```

## Sample Output
```
[2026-06-16] Nike Air Max → $67.99 (target: $65) — monitoring...
[2026-06-16] Sony WH-1000XM5 → $64.50 (target: $65) — ALERT SENT ✓
```
