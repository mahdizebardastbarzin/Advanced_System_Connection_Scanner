#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Advanced System Connection Scanner – Single File, Professional, Bilingual, Themed, Configurable
"""

import sys
import subprocess
import threading
import time
import os
import platform
import datetime
from io import BytesIO
import json

# -----------------------------
#  Dependencies
# -----------------------------
REQUIRED_PACKAGES = ["psutil", "Pillow", "requests"]


def ensure_dependencies():
    for pkg in REQUIRED_PACKAGES:
        try:
            __import__(pkg if pkg != "Pillow" else "PIL")
        except ImportError:
            print(f"Installing missing package: {pkg} ...")
            subprocess.check_call(
                [sys.executable, "-m", "pip", "install", pkg, "--quiet"]
            )
            print(f"{pkg} installed.")


ensure_dependencies()

import psutil
from PIL import Image, ImageTk
import requests
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from tkinter.scrolledtext import ScrolledText

# -----------------------------
#  Localization
# -----------------------------
TEXTS = {
    "en": {
        "title": "Advanced System Connection Scanner",
        "scan_button": "Start Full Scan",
        "stop_button": "Stop Scan",
        "clear_button": "Clear Output",
        "progress": "Scan Progress:",
        "output": "Detailed Scan Results:",
        "logged_users": "Logged-in Users",
        "network_connections": "Active Network Connections",
        "suspicious_processes": "Suspicious Processes",
        "open_ports": "Open Ports",
        "system_info": "System Information",
        "scanning_users": "Scanning logged-in users...",
        "scanning_connections": "Scanning network connections...",
        "scanning_processes": "Analyzing processes for anomalies...",
        "scanning_ports": "Scanning open ports...",
        "scan_complete": "Full scan completed successfully!",
        "no_users": "No remote or additional users detected.",
        "no_connections": "No suspicious remote connections found.",
        "no_suspicious": "No suspicious processes detected.",
        "error": "An error occurred:",
        "about": "About",
        "help": "Help",
        "settings": "Settings",
        "exit": "Exit",
        "language": "Language",
        "theme": "Theme",
        "about_text": (
            "Advanced System Connection Scanner v3.0\n\n"
            "A professional tool to monitor and detect potential unauthorized access to your system.\n\n"
            "Engineer Mahdi Zebardast Barzin\n\n"
            "https://github.com/mahdizebardastbarzin\n\n"
            "Features:\n"
            "• Real-time user detection\n"
            "• Network connection monitoring\n"
            "• Suspicious process detection\n"
            "• Open port scanning\n"
            "• Bilingual interface (English/Persian)\n"
            "• Modern dark/light themes\n"
            "• Responsive GUI layout\n"
            "• Configurable thresholds and keywords\n"
        ),
        "help_text": (
            "How to use:\n"
            "1. Click 'Start Full Scan' to begin a comprehensive scan.\n"
            "2. The tool checks:\n"
            "   - Logged-in users\n"
            "   - Active network connections\n"
            "   - Suspicious processes\n"
            "   - Open ports\n"
            "3. Use language button to toggle English/Persian.\n"
            "4. Change theme and thresholds from Settings.\n"
            "5. Use filters (top-right) to focus on sections.\n"
            "6. Save results as JSON/HTML/LOG from File menu."
        ),
        "status_ready": "Ready.",
        "status_scanning": "Scanning in progress...",
        "status_stopped": "Scan stopped by user.",
        "status_idle": "Idle.",
        "filter_all": "All",
        "filter_users": "Users",
        "filter_connections": "Connections",
        "filter_processes": "Processes",
        "filter_ports": "Ports",
        "menu_save_json": "Save as JSON",
        "menu_save_html": "Save as HTML",
        "menu_save_log": "Save as LOG",
        "menu_edit_config": "Edit Settings",
        "config_title": "Settings",
        "config_cpu_label": "CPU threshold for suspicious processes (%)",
        "config_keywords_label": "Suspicious keywords (comma separated)",
        "config_language_label": "Default language",
        "config_theme_label": "Default theme",
        "config_save": "Save",
        "config_cancel": "Cancel",
    },
    "fa": {
        "title": "اسکنر پیشرفته اتصال به سیستم",
        "scan_button": "شروع اسکن کامل",
        "stop_button": "توقف اسکن",
        "clear_button": "پاک کردن خروجی",
        "progress": "پیشرفت اسکن:",
        "output": "نتایج دقیق اسکن:",
        "logged_users": "کاربران وارد شده به سیستم",
        "network_connections": "اتصالات فعال شبکه",
        "suspicious_processes": "پروسه‌های مشکوک",
        "open_ports": "پورت‌های باز",
        "system_info": "اطلاعات سیستم",
        "scanning_users": "در حال بررسی کاربران وارد شده...",
        "scanning_connections": "در حال بررسی اتصالات شبکه...",
        "scanning_processes": "در حال تحلیل پروسه‌ها برای موارد مشکوک...",
        "scanning_ports": "در حال اسکن پورت‌های باز...",
        "scan_complete": "اسکن کامل با موفقیت به پایان رسید!",
        "no_users": "هیچ کاربر راه‌دور یا اضافی تشخیص داده نشد.",
        "no_connections": "هیچ اتصال راه‌دور مشکوکی یافت نشد.",
        "no_suspicious": "هیچ پروسه مشکوکی شناسایی نشد.",
        "error": "خطایی رخ داد:",
        "about": "درباره برنامه",
        "help": "راهنما",
        "settings": "تنظیمات",
        "exit": "خروج",
        "language": "زبان",
        "theme": "پوسته",
        "about_text": (
            "اسکنر پیشرفته اتصال به سیستم نسخه\n\n"
            "ابزاری حرفه‌ای برای مانیتورینگ و تشخیص دسترسی‌های احتمالی غیرمجاز به سیستم شما.\n\n"
            "مهندس مهدی زبردست برزین\n\n"
            "ویژگی‌ها:\n"
            "• تشخیص لحظه‌ای کاربران متصل\n"
            "• مانیتورینگ اتصالات شبکه\n"
            "• شناسایی پروسه‌های مشکوک\n"
            "• اسکن پورت‌های باز\n"
            "• رابط دو زبانه (فارسی/انگلیسی)\n"
            "• پوسته‌های مدرن تیره و روشن\n"
            "• رابط کاربری ریسپانسیو و مقیاس‌پذیر\n"
            "• تنظیم آستانه‌ها و کلیدواژه‌های مشکوک\n"
            
            
        ),
        "help_text": (
            "نحوه استفاده:\n"
            "۱. روی دکمه «شروع اسکن کامل» کلیک کنید.\n"
            "۲. برنامه موارد زیر را بررسی می‌کند:\n"
            "   - کاربران وارد شده\n"
            "   - اتصالات فعال شبکه\n"
            "   - پروسه‌های مشکوک\n"
            "   - پورت‌های باز\n"
            "۳. از دکمه بالا برای تغییر زبان استفاده کنید.\n"
            "۴. پوسته و تنظیمات را از منوی تنظیمات تغییر دهید.\n"
            "۵. از فیلترهای بالا برای تمرکز روی بخش خاصی از خروجی استفاده کنید.\n"
            "۶. خروجی را از منوی فایل به‌صورت JSON/HTML/LOG ذخیره کنید."
        ),
        "status_ready": "آماده.",
        "status_scanning": "اسکن در حال انجام...",
        "status_stopped": "اسکن توسط کاربر متوقف شد.",
        "status_idle": "در حالت انتظار.",
        "filter_all": "همه",
        "filter_users": "کاربران",
        "filter_connections": "اتصالات",
        "filter_processes": "پروسه‌ها",
        "filter_ports": "پورت‌ها",
        "menu_save_json": "ذخیره به صورت JSON",
        "menu_save_html": "ذخیره به صورت HTML",
        "menu_save_log": "ذخیره به صورت LOG",
        "menu_edit_config": "ویرایش تنظیمات",
        "config_title": "تنظیمات",
        "config_cpu_label": "آستانه CPU برای پروسه‌های مشکوک (%)",
        "config_keywords_label": "کلمات کلیدی مشکوک (جداشده با کاما)",
        "config_language_label": "زبان پیش‌فرض",
        "config_theme_label": "پوسته پیش‌فرض",
        "config_save": "ذخیره",
        "config_cancel": "انصراف",
    },
}

# -----------------------------
#  Config handling
# -----------------------------
CONFIG_PATH = "config.json"


def default_config():
    return {
        "language": "en",
        "theme": "dark",
        "cpu_threshold": 40,
        "suspicious_keywords": ["ssh", "rdp", "vnc"],
    }


def load_config():
    if not os.path.exists(CONFIG_PATH):
        cfg = default_config()
        save_config(cfg)
        return cfg
    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as f:
            cfg = json.load(f)
    except Exception:
        cfg = default_config()
    base = default_config()
    for k, v in base.items():
        if k not in cfg:
            cfg[k] = v
    return cfg


def save_config(cfg):
    with open(CONFIG_PATH, "w", encoding="utf-8") as f:
        json.dump(cfg, f, ensure_ascii=False, indent=4)


# -----------------------------
#  Scanner Logic
# -----------------------------
class SystemScanner:
    def __init__(
        self,
        progress_callback=None,
        log_callback=None,
        stop_flag=None,
        cpu_threshold=40,
        suspicious_keywords=None,
    ):
        self.progress_callback = progress_callback or (lambda _: None)
        self.log_callback = log_callback or (lambda *_: None)
        self.stop_flag = stop_flag or (lambda: False)
        self.cpu_threshold = cpu_threshold
        self.suspicious_keywords = [
            k.lower() for k in (suspicious_keywords or ["ssh", "rdp", "vnc"])
        ]

    def _set_progress(self, value):
        self.progress_callback(value)

    def _log(self, text_en, text_fa, section_tag=None):
        self.log_callback(text_en, text_fa, section_tag)

    def perform_full_scan(self, lang="en"):
        texts = TEXTS[lang]
        texts_fa = TEXTS["fa"]

        try:
            # 1) System info
            self._log(
                "=== System Information ===",
                "=== اطلاعات سیستم ===",
                "system",
            )
            os_info_en = f"OS: {platform.system()} {platform.release()}"
            os_info_fa = f"سیستم عامل: {platform.system()} {platform.release()}"
            self._log(os_info_en, os_info_fa, "system")

            host_en = f"Hostname: {platform.node()}"
            host_fa = f"نام میزبان: {platform.node()}"
            self._log(host_en, host_fa, "system")

            now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self._log(
                f"Current Time: {now_str}",
                f"زمان فعلی: {now_str}",
                "system",
            )

            self._set_progress(10)
            if self.stop_flag():
                return

            # 2) Users
            self._log(
                texts["scanning_users"],
                texts_fa["scanning_users"],
                "users",
            )
            users = psutil.users()
            if users:
                self._log(
                    f"{texts['logged_users']}:",
                    f"{texts_fa['logged_users']}:",
                    "users",
                )
                for u in users:
                    started = time.strftime(
                        "%Y-%m-%d %H:%M", time.localtime(u.started)
                    )
                    line_en = (
                        f"• User: {u.name} | Terminal: {u.terminal or 'GUI'} | "
                        f"Host: {u.host or 'Local'} | Started: {started}"
                    )
                    line_fa = (
                        f"• کاربر: {u.name} | ترمینال: {u.terminal or 'رابط گرافیکی'} | "
                        f"میزبان: {u.host or 'محلی'} | شروع: {started}"
                    )
                    self._log(line_en, line_fa, "users")
            else:
                self._log(
                    texts["no_users"],
                    texts_fa["no_users"],
                    "users",
                )

            self._set_progress(30)
            if self.stop_flag():
                return

            # 3) Network connections
            self._log(
                texts["scanning_connections"],
                texts_fa["scanning_connections"],
                "connections",
            )
            conns = psutil.net_connections(kind="inet")
            remote_conns = [c for c in conns if c.raddr and c.status == "ESTABLISHED"]
            if remote_conns:
                self._log(
                    f"{texts['network_connections']}:",
                    f"{texts_fa['network_connections']}:",
                    "connections",
                )
                for c in remote_conns[:50]:
                    try:
                        l_ip, l_port = c.laddr.ip, c.laddr.port
                    except AttributeError:
                        l_ip, l_port = c.laddr[0], c.laddr[1]
                    try:
                        r_ip, r_port = c.raddr.ip, c.raddr.port
                    except AttributeError:
                        r_ip, r_port = c.raddr[0], c.raddr[1]
                    line_en = (
                        f"→ {l_ip}:{l_port} → {r_ip}:{r_port} "
                        f"(PID: {c.pid}, Status: {c.status})"
                    )
                    line_fa = (
                        f"→ {l_ip}:{l_port} → {r_ip}:{r_port} "
                        f"(شناسه پروسه: {c.pid}, وضعیت: {c.status})"
                    )
                    self._log(line_en, line_fa, "connections")
            else:
                self._log(
                    texts["no_connections"],
                    texts_fa["no_connections"],
                    "connections",
                )

            self._set_progress(55)
            if self.stop_flag():
                return

            # 4) Suspicious processes
            self._log(
                texts["scanning_processes"],
                texts_fa["scanning_processes"],
                "processes",
            )

            suspicious = []
            for p in psutil.process_iter(["name", "cpu_percent", "memory_percent"]):
                if self.stop_flag():
                    return
                try:
                    name = p.info["name"] or ""
                    cpu = p.info["cpu_percent"] or 0.0
                    mem = p.info["memory_percent"] or 0.0
                    name_lower = name.lower()

                    reason = None
                    if cpu > self.cpu_threshold:
                        reason = f"High CPU (> {self.cpu_threshold}%)"
                    elif any(k in name_lower for k in self.suspicious_keywords):
                        reason = "Suspicious name"
                    else:
                        for conn in p.connections(kind="inet"):
                            if conn.raddr and conn.status == psutil.CONN_ESTABLISHED:
                                reason = "Active remote connection"
                                break

                    if reason:
                        suspicious.append((p, reason, cpu, mem))
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    continue

            if suspicious:
                self._log(
                    f"{texts['suspicious_processes']}:",
                    f"{texts_fa['suspicious_processes']}:",
                    "processes",
                )
                for p, reason, cpu, mem in suspicious[:50]:
                    try:
                        cpu_now = p.cpu_percent(interval=0.0)
                        mem_now = p.memory_percent()
                    except (psutil.NoSuchProcess, psutil.AccessDenied):
                        cpu_now, mem_now = cpu, mem
                    line_en = (
                        f"⚠ {p.name()} (PID: {p.pid}) | CPU: {cpu_now:.1f}% | "
                        f"Memory: {mem_now:.1f}% | Reason: {reason}"
                    )
                    line_fa = (
                        f"⚠ {p.name()} (شناسه: {p.pid}) | CPU: {cpu_now:.1f}% | "
                        f"حافظه: {mem_now:.1f}% | دلیل: {reason}"
                    )
                    self._log(line_en, line_fa, "processes")
            else:
                self._log(
                    texts["no_suspicious"],
                    texts_fa["no_suspicious"],
                    "processes",
                )

            self._set_progress(80)
            if self.stop_flag():
                return

            # 5) Open ports
            self._log(
                texts["scanning_ports"],
                texts_fa["scanning_ports"],
                "ports",
            )
            listening = [c for c in conns if c.status == psutil.CONN_LISTEN]
            if listening:
                self._log(
                    f"{texts['open_ports']}:",
                    f"{texts_fa['open_ports']}:",
                    "ports",
                )
                ports = sorted(set(c.laddr.port for c in listening if c.laddr))
                for port in ports[:50]:
                    line_en = f"Port {port} is OPEN"
                    line_fa = f"پورت {port} باز است"
                    self._log(line_en, line_fa, "ports")

            self._set_progress(100)
            self._log(
                texts["scan_complete"],
                texts_fa["scan_complete"],
                "general",
            )

        except Exception as e:
            err_en = f"{texts['error']} {e}"
            err_fa = f"{TEXTS['fa']['error']} {e}"
            self._log(err_en, err_fa, "general")


# -----------------------------
#  GUI Application
# -----------------------------
class AdvancedScannerApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.config_data = load_config()
        self.language = self.config_data.get("language", "en")
        self.theme = self.config_data.get("theme", "dark")

        self.scanning = False
        self._stop_scan_flag = False
        self._current_filter = "all"  # all/users/connections/processes/ports
        self.log_buffer = []  # برای فیلتر واقعی

        self.title(TEXTS[self.language]["title"])
        self.minsize(1000, 650)

        self.icon_image = self._load_icon()
        if self.icon_image:
            self.iconphoto(True, self.icon_image)

        self._configure_style()
        self._create_widgets()
        self._layout_widgets()
        self._configure_responsiveness()
        self._update_all_texts()

    # ------------- Icon -------------
    def _load_icon(self):
        try:
            url = "https://img.icons8.com/fluency/96/security-shield-green.png"
            resp = requests.get(url, timeout=6)
            img_data = BytesIO(resp.content)
            img = Image.open(img_data).resize((64, 64), Image.LANCZOS)
            return ImageTk.PhotoImage(img)
        except Exception:
            return None

    # ------------- Theming -------------
    def _configure_style(self):
        self.style = ttk.Style(self)
        try:
            self.style.theme_use("clam")
        except tk.TclError:
            pass
        self._apply_theme_colors()

    def _apply_theme_colors(self):
        if self.theme == "dark":
            bg = "#1e1e1e"
            fg = "#f0f0f0"
            accent = "#00bfff"
            btn_bg = "#007acc"
            text_bg = "#252526"
            text_fg = "#f0f0f0"
        else:
            bg = "#f5f5f5"
            fg = "#000000"
            accent = "#1976d2"
            btn_bg = "#4CAF50"
            text_bg = "#ffffff"
            text_fg = "#000000"

        self.configure(bg=bg)

        self.style.configure("TFrame", background=bg)
        self.style.configure("TLabel", background=bg, foreground=fg, font=("Segoe UI", 11))
        self.style.configure(
            "Title.TLabel",
            background=bg,
            foreground=accent,
            font=("Segoe UI", 14, "bold"),
        )
        self.style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=6)
        self.style.map(
            "TButton",
            background=[("active", accent)],
            foreground=[("active", "#ffffff")],
        )
        self.style.configure("Primary.TButton", background=btn_bg, foreground="#ffffff")
        self.style.configure("Danger.TButton", background="#d32f2f", foreground="#ffffff")
        self.style.configure("Warning.TButton", background="#f57c00", foreground="#ffffff")

        if hasattr(self, "output_text"):
            self.output_text.configure(
                bg=text_bg,
                fg=text_fg,
                insertbackground=text_fg,
            )
        if hasattr(self, "status_label"):
            self.status_label.configure(bg=bg, fg=fg)

    # ------------- Widgets -------------
    def _create_widgets(self):
        self._create_menubar()

        self.top_frame = ttk.Frame(self)

        self.lang_button = ttk.Button(
            self.top_frame,
            text="فارسی / English",
            command=self._toggle_language,
            style="TButton",
        )

        self.scan_button = ttk.Button(
            self.top_frame,
            text="Start Full Scan",
            style="Primary.TButton",
            command=self.start_scan,
        )
        self.stop_button = ttk.Button(
            self.top_frame,
            text="Stop Scan",
            style="Danger.TButton",
            command=self.stop_scan,
        )
        self.clear_button = ttk.Button(
            self.top_frame,
            text="Clear Output",
            style="Warning.TButton",
            command=self.clear_output,
        )

        self.filter_frame = ttk.Frame(self.top_frame)
        self.filter_buttons = {}
        self.filter_keys = ["all", "users", "connections", "processes", "ports"]
        for key in self.filter_keys:
            b = ttk.Button(
                self.filter_frame,
                text=key,
                command=lambda k=key: self._set_filter(k),
                style="TButton",
            )
            self.filter_buttons[key] = b

        self.progress_label = ttk.Label(self, text="Scan Progress:", style="Title.TLabel")
        self.progress_bar = ttk.Progressbar(
            self, orient="horizontal", mode="determinate", maximum=100
        )

        self.output_label = ttk.Label(
            self, text="Detailed Scan Results:", style="Title.TLabel"
        )

        self.output_text = ScrolledText(
            self,
            font=("Consolas", 10),
            wrap=tk.WORD,
            state=tk.NORMAL,
            undo=False,
            borderwidth=0,
            relief="flat",
        )

        self.output_text.tag_config("en", foreground="#00aa00")
        self.output_text.tag_config("fa", foreground="#66bb6a")
        self.output_text.tag_config("sep", foreground="#888888")
        self.output_text.tag_config("section_users", foreground="#42a5f5")
        self.output_text.tag_config("section_connections", foreground="#ab47bc")
        self.output_text.tag_config("section_processes", foreground="#ffa726")
        self.output_text.tag_config("section_ports", foreground="#ef5350")
        self.output_text.tag_config("section_system", foreground="#26c6da")
        self.output_text.tag_config("section_general", foreground="#999999")
        self.output_text.tag_config("dim", foreground="#999999")

        self.status_bar = tk.Frame(self, height=24, bd=0, highlightthickness=0)
        self.status_label = tk.Label(
            self.status_bar,
            text="",
            anchor="w",
            font=("Segoe UI", 9),
        )

    def _create_menubar(self):
        menubar = tk.Menu(self)
        self.config(menu=menubar)

        self.menu_file = tk.Menu(menubar, tearoff=0)
        self.menu_file.add_command(
            label="Settings",
            command=self._open_config_dialog,
        )
        self.menu_file.add_separator()
        self.menu_file.add_command(
            label="Save as JSON",
            command=self._save_json,
        )
        self.menu_file.add_command(
            label="Save as HTML",
            command=self._save_html,
        )
        self.menu_file.add_command(
            label="Save as LOG",
            command=self._save_log,
        )
        self.menu_file.add_separator()
        self.menu_file.add_command(
            label="Exit",
            command=self.quit,
        )
        menubar.add_cascade(label="File", menu=self.menu_file)

        self.menu_help = tk.Menu(menubar, tearoff=0)
        self.menu_help.add_command(
            label="About",
            command=lambda: messagebox.showinfo(
                TEXTS[self.language]["about"], TEXTS[self.language]["about_text"]
            ),
        )
        self.menu_help.add_command(
            label="Help",
            command=lambda: messagebox.showinfo(
                TEXTS[self.language]["help"], TEXTS[self.language]["help_text"]
            ),
        )
        menubar.add_cascade(label="Help", menu=self.menu_help)

    # ------------- Layout / Responsive -------------
    def _layout_widgets(self):
        self.top_frame.grid(row=0, column=0, sticky="ew", padx=10, pady=(10, 5))

        self.top_frame.columnconfigure(0, weight=0)
        self.top_frame.columnconfigure(1, weight=1)
        self.top_frame.columnconfigure(2, weight=0)
        self.top_frame.columnconfigure(3, weight=0)
        self.top_frame.columnconfigure(4, weight=0)
        self.top_frame.columnconfigure(5, weight=2)

        self.lang_button.grid(row=0, column=0, padx=(0, 8), pady=5, sticky="w")
        self.scan_button.grid(row=0, column=1, padx=4, pady=5, sticky="w")
        self.stop_button.grid(row=0, column=2, padx=4, pady=5, sticky="w")
        self.clear_button.grid(row=0, column=3, padx=4, pady=5, sticky="w")

        self.filter_frame.grid(row=0, column=5, sticky="e", padx=(10, 0))

        for i, key in enumerate(self.filter_keys):
            self.filter_frame.columnconfigure(i, weight=1)
            self.filter_buttons[key].grid(row=0, column=i, padx=2, pady=0)

        self.progress_label.grid(row=1, column=0, sticky="w", padx=10, pady=(5, 2))
        self.progress_bar.grid(row=2, column=0, sticky="ew", padx=10, pady=(0, 10))

        self.output_label.grid(row=3, column=0, sticky="w", padx=10, pady=(0, 4))
        self.output_text.grid(row=4, column=0, sticky="nsew", padx=10, pady=(0, 5))

        self.status_bar.grid(row=5, column=0, sticky="ew")
        self.status_label.pack(fill="both", expand=True, padx=10, pady=2)

    def _configure_responsiveness(self):
        self.grid_rowconfigure(4, weight=1)
        self.grid_columnconfigure(0, weight=1)

    # ------------- Text & Language -------------
    def _update_all_texts(self):
        t = TEXTS[self.language]

        self.title(t["title"])
        self.scan_button.config(text=t["scan_button"])
        self.stop_button.config(text=t["stop_button"])
        self.clear_button.config(text=t["clear_button"])
        self.progress_label.config(text=t["progress"])
        self.output_label.config(text=t["output"])

        self.lang_button.config(
            text="فارسی / English" if self.language == "en" else "English / فارسی"
        )

        self.filter_buttons["all"].config(text=t["filter_all"])
        self.filter_buttons["users"].config(text=t["filter_users"])
        self.filter_buttons["connections"].config(text=t["filter_connections"])
        self.filter_buttons["processes"].config(text=t["filter_processes"])
        self.filter_buttons["ports"].config(text=t["filter_ports"])

        self.menu_file.entryconfig(0, label=t["settings"])
        self.menu_file.entryconfig(2, label=t["menu_save_json"])
        self.menu_file.entryconfig(3, label=t["menu_save_html"])
        self.menu_file.entryconfig(4, label=t["menu_save_log"])
        self.menu_file.entryconfig(6, label=t["exit"])

        self.menu_help.entryconfig(0, label=t["about"])
        self.menu_help.entryconfig(1, label=t["help"])

        self._set_status(t["status_ready"])
        self._apply_theme_colors()

    def _set_status(self, text):
        self.status_label.config(text=text)

    # ------------- Language & Theme Toggles -------------
    def _toggle_language(self):
        self.language = "fa" if self.language == "en" else "en"
        self.config_data["language"] = self.language
        save_config(self.config_data)
        self._update_all_texts()
        self._render_filtered_output()

    def _toggle_theme(self):
        self.theme = "dark" if self.theme == "light" else "light"
        self.config_data["theme"] = self.theme
        save_config(self.config_data)
        self._apply_theme_colors()

    # ------------- Output Handling -------------
    def clear_output(self):
        self.output_text.config(state=tk.NORMAL)
        self.output_text.delete("1.0", tk.END)
        self.output_text.config(state=tk.DISABLED)
        self.log_buffer = []

    def _insert_bilingual_raw(self, en_text, fa_text, section_tag=None):
        self.output_text.config(state=tk.NORMAL)

        tag_section = "dim"
        if section_tag == "users":
            tag_section = "section_users"
        elif section_tag == "connections":
            tag_section = "section_connections"
        elif section_tag == "processes":
            tag_section = "section_processes"
        elif section_tag == "ports":
            tag_section = "section_ports"
        elif section_tag == "system":
            tag_section = "section_system"
        elif section_tag == "general":
            tag_section = "section_general"

        # فقط زبان انتخاب‌شده نمایش داده می‌شود
        if self.language == "en":
            self.output_text.insert(tk.END, en_text + "\n\n", ("en", tag_section))
        else:
            self.output_text.insert(tk.END, fa_text + "\n\n", ("fa", tag_section))

        self.output_text.config(state=tk.DISABLED)
        self.output_text.see(tk.END)

    def _render_filtered_output(self):
        self.output_text.config(state=tk.NORMAL)
        self.output_text.delete("1.0", tk.END)
        for entry in self.log_buffer:
            section = entry["section"]
            if self._current_filter != "all" and section != self._current_filter:
                continue
            self._insert_bilingual_raw(entry["en"], entry["fa"], section)
        self.output_text.config(state=tk.DISABLED)
        self.output_text.see(tk.END)

    def log_from_scanner(self, en_text, fa_text, section_tag=None):
        self.log_buffer.append(
            {
                "en": en_text,
                "fa": fa_text,
                "section": section_tag or "general",
            }
        )
        self.after(0, self._render_filtered_output)

    def set_progress_from_scanner(self, value):
        self.after(0, lambda: self.progress_bar.config(value=value))

    # ------------- Filter -------------
    def _set_filter(self, key):
        self._current_filter = key if key != "all" else "all"
        self._render_filtered_output()

    # ------------- Save Outputs -------------
    def _save_json(self):
        if not self.log_buffer:
            return
        path = filedialog.asksaveasfilename(defaultextension=".json")
        if not path:
            return
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.log_buffer, f, ensure_ascii=False, indent=4)

    def _save_html(self):
        if not self.log_buffer:
            return
        path = filedialog.asksaveasfilename(defaultextension=".html")
        if not path:
            return
        t = TEXTS[self.language]
        html_parts = [
            "<html><head><meta charset='utf-8'><title>Scan Results</title></head><body>",
            f"<h2>{t['title']}</h2>",
        ]
        for entry in self.log_buffer:
            en = entry["en"]
            fa = entry["fa"]
            if self.language == "en":
                html_parts.append(f"<p>{en}</p>")
            else:
                html_parts.append(f"<p>{fa}</p>")
        html_parts.append("</body></html>")
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(html_parts))

    def _save_log(self):
        if not self.log_buffer:
            return
        path = filedialog.asksaveasfilename(defaultextension=".log")
        if not path:
            return
        with open(path, "w", encoding="utf-8") as f:
            for entry in self.log_buffer:
                line = entry["en"] if self.language == "en" else entry["fa"]
                f.write(line + "\n")

    # ------------- Config Dialog -------------
    def _open_config_dialog(self):
        t = TEXTS[self.language]

        win = tk.Toplevel(self)
        win.title(t["config_title"])
        win.transient(self)
        win.grab_set()
        win.resizable(False, False)

        frame = ttk.Frame(win, padding=10)
        frame.grid(row=0, column=0, sticky="nsew")

        ttk.Label(frame, text=t["config_cpu_label"]).grid(
            row=0, column=0, sticky="w", pady=(0, 5)
        )
        cpu_var = tk.StringVar(value=str(self.config_data.get("cpu_threshold", 40)))
        cpu_entry = ttk.Entry(frame, textvariable=cpu_var, width=10)
        cpu_entry.grid(row=0, column=1, sticky="w", padx=(10, 0), pady=(0, 5))

        ttk.Label(frame, text=t["config_keywords_label"]).grid(
            row=1, column=0, sticky="w", pady=(0, 5)
        )
        kw_list = self.config_data.get("suspicious_keywords", ["ssh", "rdp", "vnc"])
        kw_var = tk.StringVar(value=",".join(kw_list))
        kw_entry = ttk.Entry(frame, textvariable=kw_var, width=40)
        kw_entry.grid(row=1, column=1, sticky="w", padx=(10, 0), pady=(0, 5))

        ttk.Label(frame, text=t["config_language_label"]).grid(
            row=2, column=0, sticky="w", pady=(0, 5)
        )
        lang_var = tk.StringVar(value=self.config_data.get("language", "en"))
        lang_combo = ttk.Combobox(
            frame, textvariable=lang_var, values=["en", "fa"], state="readonly", width=5
        )
        lang_combo.grid(row=2, column=1, sticky="w", padx=(10, 0), pady=(0, 5))

        ttk.Label(frame, text=t["config_theme_label"]).grid(
            row=3, column=0, sticky="w", pady=(0, 5)
        )
        theme_var = tk.StringVar(value=self.config_data.get("theme", "dark"))
        theme_combo = ttk.Combobox(
            frame,
            textvariable=theme_var,
            values=["dark", "light"],
            state="readonly",
            width=7,
        )
        theme_combo.grid(row=3, column=1, sticky="w", padx=(10, 0), pady=(0, 5))

        btn_frame = ttk.Frame(frame)
        btn_frame.grid(row=4, column=0, columnspan=2, pady=(10, 0), sticky="e")

        save_btn = ttk.Button(
            btn_frame,
            text=t["config_save"],
            command=lambda: self._save_config_dialog(
                win, cpu_var, kw_var, lang_var, theme_var
            ),
            style="Primary.TButton",
        )
        cancel_btn = ttk.Button(
            btn_frame,
            text=t["config_cancel"],
            command=win.destroy,
        )
        cancel_btn.grid(row=0, column=0, padx=(0, 5))
        save_btn.grid(row=0, column=1)

    def _save_config_dialog(self, win, cpu_var, kw_var, lang_var, theme_var):
        try:
            cpu_threshold = int(cpu_var.get().strip())
            if cpu_threshold <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Error", "CPU threshold must be a positive integer."
            )
            return

        keywords_raw = kw_var.get().strip()
        keywords = [
            k.strip() for k in keywords_raw.split(",") if k.strip()
        ] or ["ssh", "rdp", "vnc"]

        self.config_data["cpu_threshold"] = cpu_threshold
        self.config_data["suspicious_keywords"] = keywords
        self.config_data["language"] = lang_var.get()
        self.config_data["theme"] = theme_var.get()
        save_config(self.config_data)

        self.language = self.config_data["language"]
        self.theme = self.config_data["theme"]
        self._update_all_texts()
        self._apply_theme_colors()
        self._render_filtered_output()

        win.destroy()

    # ------------- Scan Control -------------
    def start_scan(self):
        if self.scanning:
            return
        self.scanning = True
        self._stop_scan_flag = False
        self.log_buffer = []
        self._render_filtered_output()

        t = TEXTS[self.language]
        self._set_status(t["status_scanning"])
        self.progress_bar.config(value=0)

        scanner = SystemScanner(
            progress_callback=self.set_progress_from_scanner,
            log_callback=self.log_from_scanner,
            stop_flag=lambda: self._stop_scan_flag,
            cpu_threshold=self.config_data.get("cpu_threshold", 40),
            suspicious_keywords=self.config_data.get("suspicious_keywords", None),
        )

        thread = threading.Thread(
            target=scanner.perform_full_scan,
            kwargs={"lang": self.language},
            daemon=True,
        )
        thread.start()

        def check_thread():
            if thread.is_alive():
                self.after(200, check_thread)
            else:
                self.scanning = False
                if not self._stop_scan_flag:
                    self._set_status(TEXTS[self.language]["status_ready"])

        self.after(200, check_thread)

    def stop_scan(self):
        if not self.scanning:
            return
        self._stop_scan_flag = True
        self.scanning = False
        t = TEXTS[self.language]
        self.log_from_scanner(
            t["status_stopped"],
            TEXTS["fa"]["status_stopped"],
            "general",
        )
        self._set_status(t["status_stopped"])


if __name__ == "__main__":
    app = AdvancedScannerApp()
    app.mainloop()
