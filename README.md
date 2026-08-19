# Today.uz — O'quv markazi tizimi

Bitta Django backend orqali ishlaydigan 3 ta bog'langan sayt:

| Sayt | Domen | Vazifasi |
|---|---|---|
| Vizit sayt | `today.uz` | Marketing, kurslar, ariza qoldirish (Lead) |
| Onlayn ta'lim (LMS) | `online.today.uz` | Video darslar, testlar, uy vazifalari |
| ERP | `erp.today.uz` | Guruhlar, to'lovlar, davomat, xodimlar |
| API | `api.today.uz` | Barcha frontendlar murojaat qiladigan yagona backend |

## Arxitektura

Uchala sayt ham **bitta Django loyiha** va **bitta PostgreSQL baza**dan foydalanadi.
Login qilish uchun **SSO** ishlatiladi: JWT token cookie `Domain=.today.uz` qilib
o'rnatiladi, shuning uchun bitta joyda login qilingan foydalanuvchi barcha
subdomainlarda avtomatik tanilgan bo'ladi.

```
Foydalanuvchi login qiladi
        |
        v
api.today.uz/auth/login/  ->  Set-Cookie: token=...; Domain=.today.uz
        |
        v
today.uz, online.today.uz, erp.today.uz — barchasi shu cookie'ni ko'radi
```

## Loyiha strukturasi

```
oquv_markaz/
├── manage.py
├── requirements.txt
├── .env.example
├── config/
│   ├── settings/
│   │   ├── base.py      # umumiy: INSTALLED_APPS, DRF, JWT, AUTH_USER_MODEL
│   │   ├── dev.py        # SQLite, localhost CORS (lokal ishlash uchun)
│   │   └── prod.py       # PostgreSQL, today.uz domenlar, SSO cookie
│   ├── urls.py
│   ├── wsgi.py / asgi.py
│
└── apps/
    ├── users/     # User modeli (role: student/teacher/manager/admin)
    ├── core/      # Course, Branch, TeacherProfile — umumiy katalog
    ├── landing/   # Lead, Testimonial, NewsPost — vizit sayt uchun
    ├── lms/       # Enrollment, Module, Lesson, Quiz, Homework
    └── erp/       # Group, GroupStudent, Payment, Attendance, Employee, Payroll
```

### Nega shunday bo'lindi

- **`core`** — `Course` va `Branch` markaziy modellar, uchala app ham shu yerdan
  import qiladi. `landing`, `lms`, `erp` bir-birini bevosita import qilmaydi —
  bu circular import muammosini oldini oladi.
- **`users`** — hamma joyda bitta `User` modeli ishlatiladi, faqat `role`
  maydoni orqali farqlanadi (student / teacher / manager / admin).

## O'rnatish

```bash
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate

pip install -r requirements.txt

cp .env.example .env               # va qiymatlarni to'ldiring

python manage.py makemigrations
python manage.py migrate

python manage.py createsuperuser

python manage.py runserver
```

Standart holatda `config.settings.dev` ishlatiladi (SQLite, localhost CORS).
Productionga chiqarishda:

```bash
export DJANGO_SETTINGS_MODULE=config.settings.prod
```

## Muhit o'zgaruvchilari (.env)

| O'zgaruvchi | Tavsif | Standart (dev) |
|---|---|---|
| `DJANGO_SECRET_KEY` | Django maxfiy kaliti | avtomatik dev key |
| `DB_NAME` | PostgreSQL baza nomi | `today_uz` |
| `DB_USER` | PostgreSQL foydalanuvchi | `postgres` |
| `DB_PASSWORD` | PostgreSQL parol | — |
| `DB_HOST` | Baza manzili | `localhost` |
| `DB_PORT` | Baza porti | `5432` |

## Texnologiyalar

- Django 5.0 + Django REST Framework
- SimpleJWT (autentifikatsiya)
- django-cors-headers (subdomainlar orasidagi CORS)
- PostgreSQL (production) / SQLite (dev)
- Pillow (rasm/media fayllar uchun)

## Holat

- [x] Loyiha strukturasi (5 ta app)
- [x] Modellar (`users`, `core`, `landing`, `lms`, `erp`)
- [x] `settings.py` (base/dev/prod + SSO/CORS)
- [ ] Migratsiyalar (`makemigrations` / `migrate`)
- [ ] Serializers va Viewlar (DRF)
- [ ] Admin panel
- [ ] JWT auth endpointlari
- [ ] Redis + Celery (bildirishnomalar uchun, keyinroq)
