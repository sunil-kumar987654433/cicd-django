# ---------- Builder Stage ----------
FROM python:3.13.16-slim AS builder

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /usr/src/app

RUN apt-get update \
    && apt-get install -y --no-install-recommends build-essential libpq-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir --prefix=/install -r requirements.txt


# ---------- Final Stage ----------
FROM python:3.13.16-slim AS app

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /usr/src/app

# PostgreSQL client library needed at runtime
RUN apt-get update \
    && apt-get install -y --no-install-recommends libpq5 \
    && rm -rf /var/lib/apt/lists/*

RUN useradd --system --no-create-home appuser

COPY --from=builder /install /usr/local
COPY . .

# Dummy values, used only during the build
RUN SECRET_KEY=build-only ALLOWED_HOSTS=localhost python manage.py collectstatic --noinput

# Fix Windows line endings and set permissions while still root
RUN sed -i 's/\r$//' entrypoint.sh \
    && chmod +x entrypoint.sh \
    && chown -R appuser:appuser /usr/src/app

USER appuser
EXPOSE 8000

ENTRYPOINT ["/usr/src/app/entrypoint.sh"]
# Production server
CMD ["gunicorn", "backend.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "2"]


# ---------- Nginx Stage ----------
FROM nginx:stable-alpine AS nginx

COPY nginx/default.conf /etc/nginx/conf.d/default.conf
COPY --from=app /usr/src/app/staticfiles /usr/share/nginx/static