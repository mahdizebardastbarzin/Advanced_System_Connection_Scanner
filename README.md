# 🛡 Advanced System Connection Scanner

**EN:** A professional, all‑in‑one system and network monitoring tool with a modern GUI, designed for security analysis and suspicious activity detection.
**FA:** یک ابزار حرفه‌ای و یکپارچه برای پایش سیستم و شبکه با رابط گرافیکی مدرن، ویژه تحلیل امنیت و شناسایی فعالیت‌های مشکوک.

---

## 📌 Project Overview | معرفی پروژه

**EN:**
Advanced System Connection Scanner is a standalone Python application that scans your operating system in real time to detect logged‑in users, active network connections, suspicious processes, and open ports. The tool is bilingual (English / Persian), theme‑aware (Dark / Light), configurable, and designed with a clean, responsive GUI.

**FA:**
اسکنر پیشرفته اتصال به سیستم یک برنامه مستقل پایتونی است که به‌صورت بلادرنگ وضعیت سیستم‌عامل را بررسی می‌کند و کاربران واردشده، اتصالات فعال شبکه، پروسه‌های مشکوک و پورت‌های باز را شناسایی می‌نماید. این ابزار دو‌زبانه (فارسی/انگلیسی)، دارای پوسته تیره و روشن، قابل پیکربندی و مجهز به رابط گرافیکی حرفه‌ای است.

---

## ✨ Key Features | ویژگی‌های کلیدی

**EN:**

* Real‑time detection of logged‑in system users
* Monitoring of active and remote network connections
* Intelligent suspicious process detection
* Open port enumeration
* Bilingual interface (English / Persian)
* Dark & Light modern themes
* Configurable CPU threshold and suspicious keywords
* Section‑based output filtering
* Export scan results (JSON / HTML / LOG)
* Responsive GUI with threaded scanning

**FA:**

* شناسایی لحظه‌ای کاربران وارد شده به سیستم
* پایش اتصالات فعال و راه‌دور شبکه
* تشخیص هوشمند پروسه‌های مشکوک
* شناسایی پورت‌های باز
* رابط کاربری دو زبانه (فارسی / انگلیسی)
* پوسته مدرن تیره و روشن
* تنظیم آستانه مصرف CPU و کلمات کلیدی مشکوک
* فیلتر خروجی بر اساس نوع داده
* خروجی گرفتن به فرمت JSON، HTML و LOG
* رابط گرافیکی روان با اسکن چندنخی

---

## 🧠 How It Works | نحوه عملکرد

**EN:**
The scanner performs a step‑by‑step analysis:

1. Collects system information (OS, hostname, time)
2. Detects logged‑in users
3. Analyzes active network connections
4. Identifies suspicious processes based on CPU usage, keywords, or remote connections
5. Lists open listening ports

Each step updates the progress bar and logs results in real time.

**FA:**
اسکنر به‌صورت مرحله‌ای عمل می‌کند:
۱. جمع‌آوری اطلاعات سیستم (سیستم‌عامل، نام میزبان، زمان)
۲. شناسایی کاربران وارد شده
۳. تحلیل اتصالات فعال شبکه
۴. تشخیص پروسه‌های مشکوک بر اساس مصرف CPU، نام یا اتصال راه‌دور
۵. نمایش پورت‌های در حال Listen

در هر مرحله، نوار پیشرفت به‌روزرسانی شده و خروجی به‌صورت لحظه‌ای ثبت می‌شود.

---

## 🖥 GUI Overview | نمای کلی رابط گرافیکی

**EN:**

* Start / Stop scan controls
* Language toggle (English / Persian)
* Section filters (Users, Connections, Processes, Ports)
* Real‑time progress bar
* Scrollable output panel
* Status bar with scan state

**FA:**

* دکمه‌های شروع و توقف اسکن
* تغییر زبان (فارسی / انگلیسی)
* فیلتر بخش‌ها (کاربران، اتصالات، پروسه‌ها، پورت‌ها)
* نوار پیشرفت اسکن
* پنل خروجی اسکرول‌دار
* نوار وضعیت برنامه

---

## 🖥 OS Compatibility | سازگاری با سیستم‌عامل‌ها

| بخش / قابلیت                                    | ویندوز | لینوکس                                                                                                  | مک                                                     |
| ----------------------------------------------- | ------ | ------------------------------------------------------------------------------------------------------- | ------------------------------------------------------ |
| **جمع‌آوری اطلاعات سیستم (OS, Hostname, Time)** | ✅ کامل | ✅ کامل                                                                                                  | ✅ کامل                                                 |
| **شناسایی کاربران وارد شده (logged-in users)**  | ✅ کامل | ⚠ محدود: کاربران لاگین‌شده با psutil.users قابل شناسایی، اما اطلاعات ترمینال و host ممکن است دقیق نباشد | ⚠ محدود: مشابه لینوکس                                  |
| **اتصالات شبکه فعال (network connections)**     | ✅ کامل | ✅ کامل، ممکن است PID پروسه‌ها محدود باشد                                                                | ✅ کامل، محدودیت مشابه لینوکس                           |
| **پروسه‌های مشکوک (suspicious processes)**      | ✅ کامل | ✅ کامل، اما دسترسی به پروسه‌های root نیازمند sudo است                                                   | ✅ کامل، مشابه لینوکس، دسترسی محدود به پروسه‌های سیستمی |
| **پورت‌های باز (open ports)**                   | ✅ کامل | ✅ کامل، ولی برخی پورت‌های سیستم ممکن است نیاز به دسترسی root داشته باشند                                | ✅ کامل، مشابه لینوکس                                   |
| **واسط گرافیکی (Tkinter GUI)**                  | ✅ کامل | ✅ کامل                                                                                                  | ✅ کامل                                                 |
| **فونت‌ها و راست‌چین/چپ‌چین**                   | ✅ کامل | ⚠ راست‌چین فارسی ممکن است نیاز به تنظیمات اضافی داشته باشد                                              | ⚠ مشابه لینوکس                                         |
| **تنظیمات ذخیره شده (config.json)**             | ✅ کامل | ✅ کامل                                                                                                  | ✅ کامل                                                 |
| **ویژگی‌های ویژه ویندوز (RDP/SSH)**             | ✅ کامل | ⚠ محدود: RDP روی لینوکس معنی ندارد، SSH و VNC بررسی می‌شوند                                             | ⚠ مشابه لینوکس                                         |
| **نصب وابستگی‌ها با pip**                       | ✅ کامل | ✅ کامل                                                                                                  | ✅ کامل                                                 |
| **عملکرد کلی Scan**                             | ✅ کامل | ⚠ تقریباً کامل، برخی اطلاعات کاربران محدود                                                              | ⚠ مشابه لینوکس                                         |

---

## ⚙ Configuration | تنظیمات

**EN:**
The application uses a `config.json` file to store settings:

* Default language
* Default theme
* CPU usage threshold
* Suspicious process keywords

All settings can be edited directly from the GUI.

**FA:**
برنامه از فایل `config.json` برای ذخیره تنظیمات استفاده می‌کند:

* زبان پیش‌فرض
* پوسته پیش‌فرض
* آستانه مصرف CPU
* کلمات کلیدی پروسه‌های مشکوک

تمام تنظیمات از داخل رابط گرافیکی قابل ویرایش هستند.

---

## 📤 Exporting Results | خروجی گرفتن

**EN:**
Scan results can be exported in three formats:

* JSON (structured data)
* HTML (readable report)
* LOG (plain text)

**FA:**
نتایج اسکن را می‌توان در سه قالب ذخیره کرد:

* JSON (داده ساخت‌یافته)
* HTML (گزارش خوانا)
* LOG (متن ساده)

---

## 🧩 Dependencies | وابستگی‌ها

**EN:**

* Python 3.8+
* psutil
* Pillow
* requests

**FA:**

* پایتون نسخه ۳.۸ یا بالاتر
* کتابخانه psutil
* کتابخانه Pillow
* کتابخانه requests

> Dependencies are installed automatically on first run.

---

## ⚠ Security Notice | هشدار امنیتی

**EN:**
This tool is designed for **defensive security and system monitoring only**. Do not use it for unauthorized surveillance or illegal monitoring activities.

**FA:**
این ابزار صرفاً برای **امنیت دفاعی و پایش سیستم** طراحی شده است. استفاده از آن برای نظارت غیرمجاز یا فعالیت‌های غیرقانونی مجاز نیست.

---

## 🛣 Roadmap | نقشه راه

**EN:**

* Advanced anomaly scoring system
* Process reputation lookup
* Network geo‑IP visualization
* Plugin‑based scan modules

**FA:**

* سیستم امتیازدهی پیشرفته برای تشخیص ناهنجاری
* بررسی اعتبار پروسه‌ها
* نمایش جغرافیایی اتصالات شبکه
* معماری افزونه‌ای برای ماژول‌های اسکن

---

## 📜 License | مجوز

**EN:**
This project is provided for educational and security research purposes.

**FA:**
این پروژه با هدف آموزشی و پژوهشی در حوزه امنیت ارائه شده است.

---

### ⭐ Final Note | یادداشت پایانی

**EN:**
Advanced System Connection Scanner is built to be clean, transparent, and extensible — a solid foundation for desktop security monitoring tools.

**FA:**
اسکنر پیشرفته اتصال به سیستم با تمرکز بر شفافیت، توسعه‌پذیری و کیفیت طراحی شده و پایه‌ای قدرتمند برای ابزارهای پایش امنیت دسکتاپ محسوب می‌شود.
