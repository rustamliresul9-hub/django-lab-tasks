from django.db import connection, transaction
from django.http import HttpResponse


def db_lab_view(request):
    output = []

    with connection.cursor() as cursor:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS lab3_students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                group_name TEXT NOT NULL,
                balance INTEGER NOT NULL
            )
        """)
        cursor.execute("DELETE FROM lab3_students")
        cursor.executemany(
            "INSERT INTO lab3_students (full_name, group_name, balance) VALUES (%s, %s, %s)",
            [
                ("Əli Məmmədov", "845a6", 120),
                ("Leyla Həsənova", "845a6", 200),
            ],
        )
        cursor.execute("SELECT id, full_name, group_name, balance FROM lab3_students")
        output.append(f"İlkin tələbələr: {cursor.fetchall()}")

    try:
        with transaction.atomic():
            with connection.cursor() as cursor:
                cursor.execute(
                    "UPDATE lab3_students SET balance = balance - 50 WHERE full_name = %s",
                    ["Əli Məmmədov"],
                )
                raise ValueError("Ödəniş təsdiqlənmədi — əməliyyat geri qaytarılır!")
    except ValueError as err:
        output.append(f"Xəta tutuldu: {err}")

    with connection.cursor() as cursor:
        cursor.execute("SELECT full_name, balance FROM lab3_students")
        output.append(f"Rollback sonrası balanslar: {cursor.fetchall()}")

    status_before = "Açıqdır" if connection.connection is not None else "Bağlıdır"
    connection.close()
    status_after = "Bağlıdır (None)" if connection.connection is None else "Açıqdır"

    output.append(f"Bağlamadan əvvəl: {status_before}")
    output.append(f"Bağlandıqdan sonra: {status_after}")

    html = "<ul>" + "".join(f"<li>{item}</li>" for item in output) + "</ul>"
    return HttpResponse(html)