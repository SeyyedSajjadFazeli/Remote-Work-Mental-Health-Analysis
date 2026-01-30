# 📊 تحلیل داده‌محور: آیا بازگشت به دفتر، آرامش ما را قربانی می‌کند؟

<p align="center">
  <img src="satisfaction_by_location.png" alt="Project Banner - Satisfaction by Work Location"/>
</p>

<p align="center">
  <a href="https://github.com/amirhfazeli866/Remote-Work-Mental-Health-Analysis/stargazers"><img src="https://img.shields.io/github/stars/amirhfazeli866/Remote-Work-Mental-Health-Analysis?style=for-the-badge&logo=github&color=FFD700" alt="Stars Badge"/></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.9%2B-blue?style=for-the-badge&logo=python" alt="Python Version Badge"/></a>
  <a href="https://github.com/amirhfazeli866/Remote-Work-Mental-Health-Analysis/blob/main/LICENSE"><img src="https://img.shields.io/github/license/amirhfazeli866/Remote-Work-Mental-Health-Analysis?style=for-the-badge&color=brightgreen" alt="License Badge"/></a>
</p>

این پروژه به تحلیل عمیق داده‌های **۵۰۰۰ کارمند** می‌پردازد تا تاثیر واقعی مدل‌های کاری **دورکاری، ترکیبی و حضوری** را بر **سلامت روان، استرس و تعادل کار و زندگی** آشکار سازد.

---

## 🔥 یافته‌های کلیدی: داستان پنهان در داده‌ها

این تحلیل صرفاً مجموعه‌ای از نمودارها نیست؛ بلکه روایتی داده‌محور از واقعیت‌های محیط کار مدرن است.

### 🏆 ۱. برنده مطلق تعادل کار و زندگی: دورکاری
داده‌ها به وضوح نشان می‌دهند کارمندان **دورکار** با اختلاف، بالاترین امتیاز را به تعادل کار و زندگی خود داده‌اند. این فقط یک مزیت نیست؛ یک خط جداکننده حیاتی بین زندگی حرفه‌ای و شخصی است.

<img src="work_life_balance_by_location.png" alt="Work-Life Balance Visualization"/>

### 🚨 ۲. هشدار داده‌ها: فرمول نابودی آرامش
خطرناک‌ترین کشف، یک رابطه معکوس و بسیار قوی **(71%-)** بین **سطح استرس** و **تعادل زندگی** بود. این یک فرمول ساده و ترسناک است: **هرچه استرس بیشتر شود، تعادل زندگی به همان نسبت نابود می‌شود.** نگران‌کننده‌تر اینکه، بالاترین سطح استرس در میان کارمندان حضوری دیده شد.

<img src="stress_level_by_location.png" alt="Stress Level Visualization"/>

### 💡 ۳. کلید نهایی: رضایت در گرو «حمایت» است، نه «مکان»
شاید بزرگترین درس این بود: رضایت نهایی، بیش از آنکه به «مکان» کار بستگی داشته باشد، به **«حمایت شرکت»** گره خورده است. این موضوع در ماتریس همبستگی به وضوح قابل مشاهده است.

<details>
  <summary>برای مشاهده ماتریس همبستگی کلیک کنید</summary>
  <img src="correlation_matrix.png" alt="Correlation Matrix"/>
</details>

---

## 🛠️ ابزارها و تکنولوژی‌ها
این پروژه با استفاده از ابزارهای استاندارد صنعت علم داده در پایتون توسعه یافته است:
- **Python 3.9+**
- **Pandas:** برای پاک‌سازی و مدیریت داده‌ها
- **Matplotlib & Seaborn:** برای بصری‌سازی حرفه‌ای و تولید نمودارها
- **Jupyter Notebook / VS Code:** برای توسعه و اجرای تعاملی کد

---

## 🚀 چگونه پروژه را اجرا کنیم؟

برای اجرای این تحلیل روی سیستم خود، مراحل زیر را دنبال کنید:

1.  **کلون کردن ریپازیتوری:**
    ```bash
    git clone https://github.com/SeyyedSajjadFazeli/Remote-Work-Mental-Health-Analysis.git
    cd Remote-Work-Mental-Health-Analysis
    ```

2.  **ایجاد و فعال‌سازی محیط مجازی:**
    ```bash
    # ایجاد محیط
    python -m venv venv
    # فعال‌سازی (ویندوز)
    .\venv\Scripts\activate
    # فعال‌سازی (مک/لینوکس)
    source venv/bin/activate
    ```

3.  **نصب پیش‌نیازها:**
    ```bash
    pip install -r requirements.txt
    ```
    *(مطمئن شوید فایل `requirements.txt` را با دستور `pip freeze > requirements.txt` ساخته‌اید.)*

4.  **اجرای اسکریپت تحلیل:**
    ```bash
    python final_analysis.py
    ```

---

## 🌟 از پروژه حمایت کنید!
اگر این تحلیل برای شما جالب یا مفید بود، حمایت شما با **ستاره ⭐ دادن** به این پروژه، به دیده شدن آن کمک بزرگی می‌کند و به من انگیزه می‌دهد تا تحلیل‌های عمیق‌تری را دنبال کنم.

همچنین، برای همکاری یا ارائه پیشنهاد، می‌توانید یک **Issue** جدید ثبت کنید.

---

## 📄 لایسنس
این پروژه تحت لایسنس MIT منتشر شده است. برای اطلاعات بیشتر فایل `LICENSE` را مطالعه کنید.
