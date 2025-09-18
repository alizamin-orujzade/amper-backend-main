#!/bin/sh
set -e

echo "Waiting for database to be ready..."
while ! nc -z $POSTGRES_HOST $POSTGRES_PORT; do
  sleep 1
done  
echo "Database is ready!"

python manage.py migrate --no-input
python manage.py collectstatic --no-input --clear
python manage.py compilemessages || true

exec uwsgi --ini /code/uwsgi.ini
# exec gunicorn amper.wsgi:application \
#   -w $(nproc) \
#   -b 0.0.0.0:9000 \
#   --timeout $TIMEOUT \
#   --access-logfile - \
#   --error-logfile - \
#   --log-level info \
#   --capture-output
