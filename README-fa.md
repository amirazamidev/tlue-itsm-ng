# فارسی‌سازی آزمایشی طلوع برای ITSM-NG 2.1.12

این بسته برای نصب Debian در کانتینر LXC است. دستور ساخت کانتینر را دوباره اجرا نکنید. پیش از نصب از کانتینر نسخه پشتیبان بگیرید. سورس نسخه v0.2.0 را از گیت‌هاب دریافت و استخراج کنید. در همان پوشه‌ای که install.py قرار دارد با حساب root اجرا کنید.

    python3 install.py check

فقط در صورت مشاهده Compatible ادامه دهید. بررسی اولیه نسخه و نقاط تغییر را بررسی می‌کند. در صورت خطا خروجی دستور زیر و پیام خطا را برای تطبیق نسخه نگه دارید.

    dpkg-query -W itsm-ng

## نصب

    python3 install.py install
    cd /usr/share/itsm-ng
    runuser -u www-data -- php -r 'require "inc/includes.php"; $c=Config::getCache("cache_trans","core",true); if ($c && !$c->clear()) {exit(1);}'
    runuser -u www-data -- php bin/console itsmng:system:clear_cache

در پنجره خصوصی مرورگر وارد شوید. در تنظیمات شخصی حساب، زبان فارسی را انتخاب و ذخیره کنید. برای پیش‌فرض سامانه نیز زبان را در تنظیمات عمومی تغییر دهید. نصب به پایگاه داده دست نمی‌زند. صفحه ورود فارسی می‌شود. رنگ و راست‌به‌چپ پنل برای زبان فارسی اعمال می‌شود. جای منوی اصلی تابع تنظیم قبلی است. نمایش ورود، ثبت تیکت، پیگیری، جست‌وجو و خروج را در محیط آزمایشی بررسی کنید.

## بازگردانی پیش از ارتقا یا در صورت مشکل

    # در پوشه سورس بسته اجرا کنید
    python3 install.py restore
    cd /usr/share/itsm-ng
    runuser -u www-data -- php -r 'require "inc/includes.php"; $c=Config::getCache("cache_trans","core",true); if ($c && !$c->clear()) {exit(1);}'
    runuser -u www-data -- php bin/console itsmng:system:clear_cache

پشتیبان فایل‌ها در /var/backups/tlue-itsm-ng ذخیره می‌شود. اگر فایل‌ها پس از نصب تغییر کرده باشند بازگردانی متوقف می‌شود تا تغییرات دیگر از دست نروند. تغییرات دستی زبان حساب را جداگانه برگردانید. ارتقای apt ممکن است تغییرات را بازنویسی کند.

## دامنه

برای دامنه پوشش و وضعیت آزمون به README.md مراجعه کنید. تقویم شمسی در این بسته وجود ندارد.

فایل ترجمه برگرفته از https://github.com/itsmng/itsm-ng/tree/v2.1.12/locales با اصلاحات فارسی طلوع تحت مجوز پروژه است. منبع قابل ویرایش fa_IR.po و متن مجوز همراه بسته است. لوگوی طلوع از https://www.tlue.ir/wp-content/uploads/2026/09/Untitled-1.png برای استفاده طلوع دریافت شده است.
