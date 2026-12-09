# Lab 4 — Django ORM, Admin və SQLite / PostgreSQL

## Layihə strukturu
- `university_portal/` — əsas Django konfiqurasiya qovluğu (`settings.py`, `urls.py`, `wsgi.py`)
- `academics/` — `Faculty`, `Course` və `Student` modelləri və admin panel tənzimləmələri
- `orm_queries.py` — `filter`, `exclude`, `order_by`, `annotate` və `select_related` sorğu nümunələri

## SQLite və PostgreSQL (`psycopg2`) fərqləri

- **Saxlanma və arxitektura:** SQLite bütün bazanı tək lokal faylda (`db.sqlite3`) saxlayır və ayrıca server prosesi tələb etmir. PostgreSQL isə müstəqil verilənlər bazası serveri kimi işləyir və Django-ya `psycopg2` sürücüsü vasitəsilə qoşulur.
- **Paralel yazma və miqyaslanma:** SQLite kiçik layihələr və test mühiti üçün rahatdır, lakin eyni anda çoxlu yazma əməliyyatlarında fayl kilidlənməsi yaradır. PostgreSQL yüksək paralelliyi, mürəkkəb sorğuları və böyük həcmli məlumatları stabil idarə edir.
- **Tətbiq sahəsi:** SQLite inkişaf (`development`) mərhələsi üçün, PostgreSQL isə real istehsal (`production`) mühiti üçün uyğundur.