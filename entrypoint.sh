#!/usr/bin/env sh
set -e

DB_HOST="${POSTGRES_HOST:-db}"
DB_PORT="${POSTGRES_PORT:-5432}"

echo "Waiting for PostgreSQL at ${DB_HOST}:${DB_PORT}"
until python -c "import socket, os; socket.create_connection((os.environ.get('POSTGRES_HOST', 'db'), int(os.environ.get('POSTGRES_PORT', '5432'))), timeout=2)" 2>/dev/null; do
  sleep 1
done
echo "PostgreSQL is available"

python manage.py migrate --noinput
python manage.py collectstatic --noinput

exec "$@"
