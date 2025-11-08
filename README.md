# Trader Bot — data ingest scaffold

هدف
- دریافت داده‌های بازار از منابع مختلف (offline, TwelveData REST/WS, TradingView webhooks) برای بک‌تست، تحلیل و ربات ترید.

Quickstart (Windows / PowerShell)
1. ساخت و فعال‌سازی محیط مجازی:
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```
2. نصب وابستگی‌ها:
```powershell
pip install --upgrade pip
pip install -r requirements.txt
# اگر requirements.txt ندارید، حداقل pytest, flask, pandas, requests را نصب کنید
pip install pytest flask pandas requests
```
3. اجرای CLI (مثال‌ها):
```powershell
# منبع آفلاین با فایل CSV
.venv\Scripts\python.exe -m src.cli --source offline --file-path tests/fixtures/sample_ohlcv.csv

# TwelveData REST با api-key
.venv\Scripts\python.exe -m src.cli --source twelvedata_api --api-key YOUR_KEY
```

اجرای تست‌ها
```powershell
.venv\Scripts\python.exe -m pytest -q
# یا برای جزئیات بیشتر:
.venv\Scripts\python.exe -m pytest -vv -s
```

توسعه وب‌هوک محلی با ngrok
1. از سایت ngrok دانلود و نصب کنید.
2. سرور محلی وب‌هوک را اجرا کنید (نمونه با Flask app factory):
```powershell
$env:WEBHOOK_SECRET="mysecret"
python - <<'PY'
from src.data.tradingview_webhook import create_app
app = create_app()
app.run(host="0.0.0.0", port=5000)
PY
```
3. در ترمینال جدید ngrok را اجرا کنید:
```powershell
ngrok http 5000
```
4. آدرس فوروارد شده (https://xxxx.ngrok.io) را در قسمت URL وب‌هوک TradingView وارد کنید و هدر `X-Webhook-Token: mysecret` را تنظیم کنید.

ذخیره کلیدها و تنظیمات (محیطی)
- TWELVEDATA_API_KEY — کلید API برای TwelveData (قابل استفاده از طریق CLI یا کد)
- WEBHOOK_SECRET — توکن برای اعتبارسنجی درخواست‌های webhook
- LOG_LEVEL — سطح لاگ (DEBUG/INFO/WARNING/ERROR)

نمونه تنظیم در PowerShell:
```powershell
$env:TWELVEDATA_API_KEY="your_api_key"
$env:WEBHOOK_SECRET="mysecret"
$env:LOG_LEVEL="DEBUG"
```

نکات کوتاه
- برای CI از متغیرهای محیطی امن استفاده کنید (Secrets).
- فایل‌های واقعی داده را در repo قرار ندهید؛ برای تست از fixtures یا tmp_path استفاده کنید.
- اگر خواستید من یک اسکریپت شروع یا مثال کامل برای اجرای webhook بسازم، اطلاع دهید.
