FROM python:3.10

ENV PYTHONUNBUFFERED 1
ENV APP_ROOT /code
ENV DEBUG False

ADD requirements.txt /requirements.txt

RUN pip3 install virtualenvwrapper
RUN python3 -m venv /venv
RUN /venv/bin/pip3 install -U pip
RUN /venv/bin/pip3 install --no-cache-dir -r /requirements.txt
RUN apt-get update && apt-get install -y netcat-openbsd

RUN mkdir ${APP_ROOT}
WORKDIR ${APP_ROOT}
ADD . ${APP_ROOT}
# COPY mime.types /etc/mime.types

COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

EXPOSE 8000

ENTRYPOINT ["/entrypoint.sh"]