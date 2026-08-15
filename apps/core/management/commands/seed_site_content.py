from io import BytesIO

from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from django.core.files.storage import default_storage
from PIL import Image, ImageDraw, ImageFont

from apps.blog.models import Category, Post
from apps.core.models import Testimonial
from apps.portfolio.models import Portfolio
from apps.services.models import Service


class Command(BaseCommand):
    help = "Create complete demo content and local images for the IT services site."

    palettes = [
        ((12, 36, 64), (25, 118, 210)),
        ((17, 67, 57), (20, 184, 166)),
        ((66, 35, 90), (168, 85, 247)),
        ((102, 56, 20), (245, 158, 11)),
        ((28, 44, 70), (14, 165, 233)),
    ]

    services = [
        ("برنامه‌نویسی و توسعه نرم‌افزار", "programming", "ساخت نرم‌افزارهای اختصاصی برای ساده‌تر شدن فرآیندهای کسب‌وکار.", "از تحلیل نیازمندی تا طراحی معماری، توسعه، تست و پشتیبانی، محصول شما را با رویکردی قابل نگهداری می‌سازیم.", "code"),
        ("طراحی سایت و اپلیکیشن", "web-and-app", "طراحی سایت‌های شرکتی، فروشگاهی و اپلیکیشن‌های کاربردی.", "تجربه کاربری، طراحی رابط، توسعه Backend و Frontend را در یک مسیر منسجم به محصولی سریع و ریسپانسیو تبدیل می‌کنیم.", "web"),
        ("شبکه و پشتیبانی IT", "network-support", "راه‌اندازی، نگهداری و پشتیبانی شبکه برای تیم‌های کوچک و بزرگ.", "از طراحی شبکه و Wi-Fi سازمانی تا مانیتورینگ، امنیت، رفع خرابی و پشتیبانی مستمر زیرساخت کنار شما هستیم.", "network"),
        ("راه‌اندازی و مدیریت سرور", "server-management", "راه‌اندازی سرورهای Linux و Windows با پشتیبان‌گیری و مانیتورینگ.", "سرور، مجازی‌سازی، سرویس‌های شبکه، Docker، Backup و پایش سلامت را امن و مستند پیاده‌سازی می‌کنیم.", "server"),
        ("مشاوره فناوری اطلاعات", "it-consulting", "مشاوره فنی برای انتخاب مسیر درست فناوری و زیرساخت.", "وضعیت فعلی را بررسی می‌کنیم، اولویت‌ها را مشخص می‌کنیم و نقشه راهی عملی برای رشد، امنیت و کاهش هزینه ارائه می‌دهیم.", "consulting"),
    ]

    articles = [
        ("چطور برای یک کسب‌وکار کوچک شبکه امن طراحی کنیم؟", "network", "راهنمای انتخاب توپولوژی، تجهیزات و سیاست‌های دسترسی برای شبکه‌های کوچک.", "شبکه خوب فقط چند کابل و مودم نیست؛ باید از ابتدا برای رشد، پشتیبانی و امنیت طراحی شود.", "امنیت شبکه"),
        ("راهنمای انتخاب سرور Linux یا Windows", "servers", "تفاوت‌های مهم دو انتخاب محبوب سرور و زمان مناسب استفاده از هرکدام.", "انتخاب سیستم‌عامل سرور به سرویس‌ها، مهارت تیم، بودجه و نیازمندی‌های نگهداری بستگی دارد.", "مدیریت سرور"),
        ("۷ نکته مهم قبل از طراحی سایت فروشگاهی", "web", "قبل از شروع توسعه فروشگاه آنلاین این تصمیم‌های مهم را مشخص کنید.", "یک فروشگاه موفق با انتخاب پلتفرم شروع نمی‌شود؛ با شناخت مشتری، فرآیند سفارش و برنامه رشد شروع می‌شود.", "طراحی سایت"),
        ("پشتیبان‌گیری 3-2-1 چیست و چرا مهم است؟", "backup", "با قانون ساده 3-2-1 ریسک از دست رفتن اطلاعات را کاهش دهید.", "پشتیبان‌گیری زمانی ارزش دارد که منظم، جدا از سیستم اصلی و به‌صورت دوره‌ای بازیابی آن آزمایش شده باشد.", "امنیت اطلاعات"),
        ("مراحل ساخت یک نرم‌افزار اختصاصی موفق", "software", "از کشف مسئله تا انتشار و پشتیبانی، مسیر ساخت محصول را بشناسید.", "پروژه نرم‌افزاری زمانی موفق است که مسئله واقعی را حل کند و تیم بتواند آن را در طول زمان توسعه دهد.", "برنامه‌نویسی"),
        ("مانیتورینگ زیرساخت برای تیم‌های غیرمتخصص", "monitoring", "چطور با شاخص‌های ساده سلامت سرویس‌ها را زودتر تشخیص دهیم؟", "مانیتورینگ باید به جای تولید هشدارهای زیاد، نشانه‌های قابل اقدام درباره سلامت سرویس‌ها ارائه کند.", "زیرساخت"),
        ("راهنمای امنیت حساب‌های سازمانی", "security", "اصول MFA، مدیریت دسترسی و حداقل سطح دسترسی برای سازمان‌ها.", "امنیت حساب‌ها با رمز پیچیده تمام نمی‌شود؛ هویت، دسترسی و ثبت رویدادها باید کنار هم مدیریت شوند.", "امنیت"),
        ("Docker چه مشکلی را برای تیم توسعه حل می‌کند؟", "devops", "تصویری عملی از نقش کانتینرها در توسعه و استقرار نرم‌افزار.", "Docker محیط اجرای قابل تکرار می‌سازد و فاصله میان توسعه، تست و Production را کمتر می‌کند.", "DevOps"),
        ("چطور هزینه زیرساخت را کنترل کنیم؟", "infrastructure", "با چند تصمیم معماری و مانیتورینگ، هزینه‌های اضافه را پیدا کنید.", "کاهش هزینه به معنای حذف سرویس‌های ضروری نیست؛ یعنی منابع را اندازه‌گیری و متناسب با استفاده تنظیم کنیم.", "مشاوره IT"),
        ("چک‌لیست آماده‌سازی سایت برای انتشار", "seo", "فهرست کنترل فنی برای انتشار امن، سریع و قابل پیدا شدن سایت.", "قبل از انتشار باید سرعت، لینک‌ها، متادیتا، امنیت، پشتیبان‌گیری و مسیرهای خطا بررسی شوند.", "SEO فنی"),
    ]

    portfolio_data = [
        ("سامانه مدیریت ارتباط با مشتریان", "برنامه‌نویسی", "Django، PostgreSQL، Vue.js"),
        ("داشبورد تحلیل فروش سازمانی", "برنامه‌نویسی", "Python، REST API، Chart.js"),
        ("سیستم مدیریت موجودی انبار", "برنامه‌نویسی", "Django، Redis، PostgreSQL"),
        ("سامانه نوبت‌دهی خدمات", "برنامه‌نویسی", "Django، Celery، PostgreSQL"),
        ("پرتال منابع انسانی شرکت", "برنامه‌نویسی", "Python، Django، HTMX"),
        ("سامانه تیکتینگ پشتیبانی", "برنامه‌نویسی", "Django، PostgreSQL، Tailwind"),
        ("پلتفرم آموزش آنلاین سازمانی", "برنامه‌نویسی", "Django، REST، React"),
        ("نرم‌افزار مدیریت قراردادها", "برنامه‌نویسی", "Python، PostgreSQL، Docker"),
        ("سامانه مدیریت ناوگان", "برنامه‌نویسی", "Django، Maps API، Redis"),
        ("اتوماسیون گردش کار اداری", "برنامه‌نویسی", "Python، Django، Celery"),
        ("درگاه یکپارچه سرویس‌های سازمانی", "برنامه‌نویسی", "REST API، Docker، Nginx"),
        ("فروشگاه آنلاین تجهیزات دیجیتال", "سایت و اپلیکیشن", "Django، PostgreSQL، Tailwind"),
        ("سایت شرکتی راهکارهای مهندسی", "سایت و اپلیکیشن", "Django، Tailwind، SEO"),
        ("وب‌اپلیکیشن رزرو اقامتگاه", "سایت و اپلیکیشن", "Django، REST، JavaScript"),
        ("پرتال خدمات درمانی", "سایت و اپلیکیشن", "Django، PostgreSQL، Alpine.js"),
        ("سامانه سفارش آنلاین رستوران", "سایت و اپلیکیشن", "Django، Redis، PWA"),
        ("سایت املاک و مدیریت فایل", "سایت و اپلیکیشن", "Django، PostgreSQL، Map API"),
        ("پلتفرم ثبت‌نام رویدادها", "سایت و اپلیکیشن", "Django، REST، Tailwind"),
        ("بازارچه فروشندگان محلی", "سایت و اپلیکیشن", "Django، PostgreSQL، Celery"),
        ("اپلیکیشن پیگیری ارسال سفارش", "سایت و اپلیکیشن", "REST API، React Native، Django"),
        ("داشبورد SaaS مدیریت تیم", "سایت و اپلیکیشن", "Django، Vue.js، PostgreSQL"),
        ("پرتال مدرسه و ارتباط والدین", "سایت و اپلیکیشن", "Django، HTMX، PostgreSQL"),
        ("شبکه امن دفتر مرکزی", "شبکه و پشتیبانی", "MikroTik، VLAN، Firewall"),
        ("اتصال امن شعب یک مجموعه", "شبکه و پشتیبانی", "VPN، MikroTik، Monitoring"),
        ("شبکه Wi-Fi سازمانی", "شبکه و پشتیبانی", "Ubiquiti، VLAN، RADIUS"),
        ("مرکز مانیتورینگ تجهیزات", "شبکه و پشتیبانی", "Zabbix، Grafana، Linux"),
        ("پیاده‌سازی فایروال سازمانی", "شبکه و پشتیبانی", "FortiGate، VLAN، VPN"),
        ("راه‌اندازی VoIP داخلی", "شبکه و پشتیبانی", "Asterisk، SIP، Linux"),
        ("زیرساخت شبکه دوربین مداربسته", "شبکه و پشتیبانی", "PoE، VLAN، Storage"),
        ("شبکه پشتیبان‌گیری مرکزی", "شبکه و پشتیبانی", "Veeam، NAS، Network"),
        ("کنترل دسترسی و شبکه مهمان", "شبکه و پشتیبانی", "RADIUS، Wi-Fi، Firewall"),
        ("محیط کار امن از راه دور", "شبکه و پشتیبانی", "VPN، MFA، Policy"),
        ("مرکز عملیات شبکه کوچک", "شبکه و پشتیبانی", "Zabbix، Grafana، Alerting"),
        ("استانداردسازی کابل‌کشی دیتاسنتر", "شبکه و پشتیبانی", "Rack، Fiber، Documentation"),
        ("وب‌سرور Linux مقیاس‌پذیر", "سرور و زیرساخت", "Linux، Nginx، Docker"),
        ("دامین کنترلر Windows Server", "سرور و زیرساخت", "Windows Server، Active Directory"),
        ("کلاستر مجازی‌سازی سازمانی", "سرور و زیرساخت", "Proxmox، ZFS، Linux"),
        ("سرور ایمیل و تقویم سازمانی", "سرور و زیرساخت", "Linux، SMTP، Backup"),
        ("سامانه پشتیبان‌گیری سرورها", "سرور و زیرساخت", "Veeam، NAS، S3"),
        ("زیرساخت Docker برای تیم توسعه", "سرور و زیرساخت", "Docker، GitLab CI، Linux"),
        ("Pipeline استقرار خودکار", "سرور و زیرساخت", "CI/CD، Docker، Nginx"),
        ("مانیتورینگ سلامت سرورها", "سرور و زیرساخت", "Prometheus، Grafana، Linux"),
        ("پایگاه داده با دسترس‌پذیری بالا", "سرور و زیرساخت", "PostgreSQL، Replication، Linux"),
        ("فضای ذخیره‌سازی متمرکز", "سرور و زیرساخت", "TrueNAS، ZFS، 10GbE"),
        ("مهاجرت سرویس‌ها به زیرساخت ابری", "سرور و زیرساخت", "Linux، Docker، Cloud"),
        ("نقشه راه فناوری یک شرکت خدماتی", "مشاوره فناوری", "Audit، Roadmap، Documentation"),
        ("ارزیابی امنیت زیرساخت", "مشاوره فناوری", "Security Audit، Risk Matrix"),
        ("ممیزی شبکه و سرور سازمان", "مشاوره فناوری", "Infrastructure Audit، Report"),
        ("طراحی استراتژی مهاجرت ابری", "مشاوره فناوری", "Cloud Strategy، Cost Model"),
        ("برنامه تحول دیجیتال فرآیندها", "مشاوره فناوری", "Process Mapping، Roadmap"),
        ("طرح تداوم کسب‌وکار و بازیابی", "مشاوره فناوری", "DRP، BCP، Backup"),
        ("بازبینی معماری نرم‌افزار", "مشاوره فناوری", "Architecture Review، ADR"),
        ("انتخاب و ارزیابی تأمین‌کننده IT", "مشاوره فناوری", "RFP، Evaluation Matrix"),
        ("چارچوب حاکمیت داده", "مشاوره فناوری", "Data Governance، Policy"),
        ("بررسی فنی SEO و عملکرد سایت", "مشاوره فناوری", "Technical SEO، Lighthouse"),
        ("طراحی نقشه اتوماسیون فرآیند", "مشاوره فناوری", "Process Automation، API"),
    ]

    testimonials = [
        ("سارا احمدی", "مدیرعامل، فروشگاه آوید", "تیم ITCore | از ایده تا اجرا از مرحله شناخت نیاز تا تحویل فروشگاه کنار ما بود. نتیجه، سایتی سریع و قابل مدیریت شد که تیم ما واقعاً از کار کردن با آن لذت می‌برد."),
        ("امیر رضایی", "مدیر فناوری، شرکت داده‌گستر", "با بازطراحی شبکه و مانیتورینگ زیرساخت، قطعی‌های تکراری ما به شکل محسوسی کمتر شد و حالا وضعیت سرویس‌ها را شفاف می‌بینیم."),
        ("نگار کریمی", "مدیر پروژه، استودیو هفت", "پیشنهادهای فنی شفاف و مرحله‌بندی پروژه باعث شد بدون سردرگمی تصمیم بگیریم و محصول را طبق برنامه به انتشار برسانیم."),
        ("محمد حیدری", "بنیان‌گذار، پلتفرم همکار", "راه‌اندازی سرور و فرآیند پشتیبان‌گیری با مستندات کامل انجام شد. مهم‌تر از اجرا، پاسخ‌گویی سریع تیم بعد از تحویل بود."),
        ("الهام موسوی", "مدیر عملیات، مجموعه مسیر", "مشاوره فنی ITCore | از ایده تا اجرا کمک کرد اولویت‌های واقعی‌مان را از ایده‌های پراکنده جدا کنیم و یک نقشه راه قابل اجرا داشته باشیم."),
    ]

    def handle(self, *args, **options):
        for name, role, quote in self.testimonials:
            Testimonial.objects.update_or_create(
                name=name,
                defaults={"role": role, "quote": quote, "is_active": True},
            )

        for index, (title, slug, short_description, description, icon) in enumerate(self.services, start=1):
            service, _ = Service.objects.update_or_create(
                slug=slug,
                defaults={
                    "title": title,
                    "short_description": short_description,
                    "description": description,
                    "icon": icon,
                    "order": index,
                    "is_active": True,
                },
            )
            self.save_image(service, f"services/{slug}.png", f"SERVICE {index:02d}", index)

        categories = {}
        for _, category_slug, _, _, category_title in self.articles:
            categories[category_slug], _ = Category.objects.get_or_create(
                slug=category_slug,
                defaults={"title": category_title},
            )

        for index, (title, category_slug, short_description, summary, _) in enumerate(self.articles, start=1):
            slug = f"article-{index:02d}"
            post, _ = Post.objects.update_or_create(
                slug=slug,
                defaults={
                    "category": categories[category_slug],
                    "title": title,
                    "short_description": short_description,
                    "content": f"<h2>{title}</h2><p>{summary}</p><h3>نکات کلیدی</h3><ul><li>نیاز واقعی کسب‌وکار را قبل از انتخاب ابزار بررسی کنید.</li><li>امنیت، پشتیبان‌گیری و قابلیت نگهداری را از ابتدا در نظر بگیرید.</li><li>راهکار را با شاخص‌های قابل اندازه‌گیری ارزیابی کنید.</li></ul><p>اگر برای اجرای این مسیر به راهنمایی نیاز دارید، تیم ITCore | از ایده تا اجرا آماده بررسی پروژه شماست.</p>",
                    "author": "تیم فنی ITCore | از ایده تا اجرا",
                    "is_active": True,
                },
            )
            self.save_image(post, f"blog/{slug}.png", f"ARTICLE {index:02d}", index + 5)

        if len(self.portfolio_data) != 56:
            raise RuntimeError("Portfolio seed must contain exactly 56 projects.")
        for index, (title, category, technologies) in enumerate(self.portfolio_data, start=1):
            slug = f"project-{index:02d}"
            portfolio, _ = Portfolio.objects.update_or_create(
                slug=slug,
                defaults={
                    "title": title,
                    "short_description": f"طراحی و اجرای راهکار {title} برای یک مجموعه در حوزه {category}.",
                    "description": f"این پروژه با تمرکز بر نیازهای واقعی مجموعه، مستندسازی فنی، امنیت و امکان توسعه در آینده اجرا شده است. حوزه پروژه: {category}.",
                    "category": category,
                    "technologies": technologies,
                    "project_url": "",
                    "is_active": True,
                },
            )
            self.save_image(portfolio, f"portfolio/{slug}.png", f"PROJECT {index:02d}", index + 10)

        self.stdout.write(self.style.SUCCESS("Seeded 5 services, 10 articles, 56 portfolio projects and 5 testimonials with images."))

    def save_image(self, instance, filename, label, palette_index):
        first, second = self.palettes[palette_index % len(self.palettes)]
        image = Image.new("RGB", (1200, 760), first)
        draw = ImageDraw.Draw(image)
        for step in range(0, 1400, 100):
            draw.line((0, step, 1200, step - 260), fill=second, width=3)
        draw.ellipse((760, -120, 1320, 440), fill=second)
        draw.rounded_rectangle((70, 70, 1130, 690), radius=32, outline=(255, 255, 255), width=3)
        font = ImageFont.load_default()
        draw.text((110, 115), label, fill=(255, 255, 255), font=font)
        draw.text((110, 635), "ITCORE / FROM IDEA TO EXECUTION", fill=(255, 255, 255), font=font)
        buffer = BytesIO()
        image.save(buffer, format="PNG", optimize=True)
        default_storage.delete(filename)
        default_storage.save(filename, ContentFile(buffer.getvalue()))
        instance.image.name = filename
        instance.save(update_fields=["image"])