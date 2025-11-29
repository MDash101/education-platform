# كيفية نشر الموقع (GitHub Pages / Netlify / محلياً)

## نشر سريع على GitHub Pages (الطريقة الموصى بها لمشاريع ثابتة)
1. أنشئ repository جديد على GitHub (تأكد أن اسمه مناسب، مثال: `university-projects-site`).  
2. انسخ ملفات الحزمة إلى مجلد المشروع المحلي، أو فك الملف المضغوط هنا.  
3. افتح سطر الأوامر داخل المجلد ثم نفّذ:
   ```bash
   git init
   git add .
   git commit -m "Initial site upload"
   git branch -M main
   git remote add origin https://github.com/<your-username>/<repo>.git
   git push -u origin main
   ```
4. بعد الدفع (push)، ستعمل GitHub Actions workflow الموجودة في `.github/workflows/pages.yml` تلقائياً ونشر الموقع عبر GitHub Pages في صفحة repository → Settings → Pages (الغالبية يتم إكمالها تلقائياً).

## نشر عبر Netlify (أسهل - اسحب وأفلت)
1. افتح https://app.netlify.com/ (أنشئ حساب لو لم يكن لديك).  
2. من لوحة التحكم اسحب ملف ZIP للحزمة (education_platform_site_deployable.zip) إلى "Sites" أو اتبع ربط الـ Git repo.  
3. تأكد أن إعداد الـ publish directory هو `/` أو اترك الإعدادات الافتراضية.  
4. الموقع سيصبح متاحًا عبر نطاق Netlify الممنوح أو نطاقك الخاص.

## تشغيل محلي سريع
1. فكّ الملف المضغوط.  
2. شغّل:
   ```bash
   python3 serve.py
   ```
3. افتح http://localhost:8000 في المتصفح.

## ملاحظات
- الموقع **ثابت**: لا يتضمن قاعدة بيانات أو تسجيل مستخدمين. لإضافة وظائف ديناميكية، يمكن ربطه بباكند أو استخدام خدمات جاهزة (Firebase, Supabase, أو أي REST API).
- إذا رغبت، أستطيع تجهيز مشروع Node/Express أو ASP.NET Core باكند وتهيئته مع قاعدة بيانات SQLite أو PostgreSQL، ثم تضمينه في نفس repo.
