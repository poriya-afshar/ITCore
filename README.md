پروژه Django شخصی — تنظیم و اجرا

این مخزن یک وب‌سایت Django دارد با اپلیکیشن‌های `blog`, `contact`, `core`, `portfolio`, `services`.

پیش‌نیازها
- Python 3.11 یا جدیدتر
- virtualenv (پیشنهادی)

راه‌اندازی محلی
1. ساخت virtualenv و فعال‌سازی (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. نصب وابستگی‌ها:

```powershell
.venv\Scripts\python -m pip install -r requirements.txt
```

3. مهاجرت دیتابیس و اجرای سرور:

```powershell
.venv\Scripts\python manage.py migrate
.venv\Scripts\python manage.py runserver
```

تست‌ها
برای اجرای تست‌ها:

```powershell
.venv\Scripts\python manage.py test --verbosity=2
```

بارگذاری روی GitHub — مراحل سریع
1. اگر هنوز مخزن Git محلی ندارید، این دستورها را اجرا کنید:

```bash
git init
git add .
git commit -m "Initial commit"
```

2. برای ارسال به یک مخزن جدید در GitHub:

```bash
git remote add origin https://github.com/<username>/<repo>.git
git branch -M main
git push -u origin main
```

نکات بیشتر
- فایل `db.sqlite3` نادیده گرفته می‌شود در `.gitignore` به همراه پوشه‌های مجازی و کش‌ها.
- اگر قصد دارید به صورت امن تنظیمات حساس را نگهداری کنید، از فایل `.env` و روش‌هایی مثل GitHub Secrets برای CI/CD استفاده کنید.

باگ‌ها و تست‌ها
- من تست‌ها را اجرا کردم؛ همه تست‌های موجود در حال حاضر پاس شدند.

اگر بخواهی، می‌توانم مخزن را برای شما روی GitHub ایجاد کنم و push را انجام دهم (برای این کار نیاز به دسترسی به توکن یا انجام مرحله از سمت شما دارم). 
