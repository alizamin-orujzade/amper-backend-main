#!/bin/sh
set -e

echo "Waiting for database to be ready..."
while ! nc -z $POSTGRES_HOST $POSTGRES_PORT; do
  sleep 1
done
echo "Database is ready!"

python manage.py migrate --no-input
python manage.py collectstatic --no-input
python manage.py compilemessages || true

exec gunicorn config.wsgi:application -w $(nproc) -b 0.0.0.0:8000 --timeout $TIMEOUT
