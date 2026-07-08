# DevOps HW4: Dockerized Django + PostgreSQL + Nginx

A multi service web application, fully containerized with Docker and Docker Compose.

## Stack

| Service | Technology                        | Role                             |
|---------|-----------------------------------|----------------------------------|
| `web`   | Django 5 + gunicorn (Python 3.12) | Web application                  |
| `db`    | PostgreSQL 16                     | Database                         |
| `nginx` | Nginx 1.27                        | Reverse proxy on `http://localhost` |

## Project layout

```
Dockerfile              Django application image
docker-compose.yml      Definition of all three services
entrypoint.sh           Wait for DB, run migrations, collectstatic, gunicorn
requirements.txt        Python dependencies
.env.example            Sample environment variables
nginx/nginx.conf        Proxy config (location / to django:8000)
manage.py               Django entry point
config/
    settings.py         Settings with PostgreSQL
    urls.py             Landing page and /admin
    wsgi.py             WSGI application for gunicorn
    asgi.py             ASGI application
    __init__.py
```

## Run

```bash
docker-compose up -d --build
```

Once the stack is up:

* Web application: <http://localhost>
* Admin panel: <http://localhost/admin/>

The landing page also reports the PostgreSQL connection status.

## Useful commands

```bash
docker-compose ps
docker-compose logs -f web
docker-compose exec web python manage.py createsuperuser
docker-compose down
docker-compose down -v
```

## Design notes

* The `web` service has the network alias `django`, so the Nginx config from the task (`proxy_pass http://django:8000`) works unchanged.
* A healthcheck on `db` combined with `depends_on: condition: service_healthy` makes Django start only after PostgreSQL is ready.
* gunicorn listens on `0.0.0.0:8000` so it is reachable from the Docker network.
* WhiteNoise serves static files (including the admin CSS) without a separate volume.
* Only Nginx is published to the host (port 80); Django and PostgreSQL stay inside the network.
* The image runs as the unprivileged user `appuser`.
