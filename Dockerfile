# Use an official Python runtime as a parent image
FROM python:3.12-slim

# Set work directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    nodejs \
    npm \
    libpq-dev \
    gcc \
    && rm -rf /var/lib/apt/lists/* \
    && npm install -g pnpm

# Install Python dependencies
COPY requirements.txt /app/
RUN pip install --upgrade pip && pip install -r requirements.txt

# Copy project
COPY . /app/

# Install frontend dependencies and build
WORKDIR /app/web/frontend
RUN pnpm install --frozen-lockfile
RUN pnpm run build

# Move back to the main app directory
WORKDIR /app

# Collect static files
RUN python web/manage.py collectstatic --noinput

# Run migrations
# RUN python web/manage.py migrate

# Run gunicorn
CMD ["gunicorn", "--chdir", "web", "--bind", "0.0.0.0:3000", "web.asgi:application", "-k", "uvicorn.workers.UvicornWorker"]
