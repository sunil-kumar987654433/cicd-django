#!/bin/sh
set -e

echo "Applying migrations..."
python manage.py migrate --noinput

echo "Collecting static files..."
python manage.py collectstatic --noinput

exec gunicorn backend.wsgi:application \
    --bind 0.0.0.0:8000  \
    --workers 2

echo "Starting: $*"
exec "$@"