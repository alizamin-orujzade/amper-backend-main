FROM python:3.10

ENV PYTHONUNBUFFERED=1
ENV APP_ROOT=/code
ENV DEBUG=False

RUN apt-get update && apt-get install -y --no-install-recommends netcat-openbsd \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt /requirements.txt
RUN pip install --no-cache-dir -U pip \
    && pip install --no-cache-dir -r /requirements.txt

WORKDIR ${APP_ROOT}
COPY . ${APP_ROOT}

# Entrypoint script
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

EXPOSE 8000

ENTRYPOINT ["/entrypoint.sh"]