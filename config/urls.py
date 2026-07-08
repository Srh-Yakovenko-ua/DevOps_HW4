"""URL configuration for the config project."""

from django.contrib import admin
from django.db import connection
from django.http import HttpResponse
from django.urls import path


def index(request):
    try:
        connection.ensure_connection()
        db_status = "connected" if connection.is_usable() else "unusable"
    except Exception as exc:
        db_status = f"error: {exc}"

    html = f"""<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Dockerized Django</title>
</head>
<body>
    <h1>Django is running</h1>
    <p>Served by gunicorn behind Nginx.</p>
    <p>Database ({connection.vendor}): {db_status}</p>
    <p><a href="/admin/">Admin panel</a></p>
</body>
</html>"""
    return HttpResponse(html)


urlpatterns = [
    path("", index, name="index"),
    path("admin/", admin.site.urls),
]
