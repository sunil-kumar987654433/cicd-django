#!/bin/sh
set -e




# Local only: set RUN_MIGRATIONS=true in .env.prod
if [ "$RUN_MIGRATIONS" = "true" ]; then
    python manage.py migrate --noinput
fi

exec "$@"