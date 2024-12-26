#!/usr/bin/env bash
# Exit on error
set -o errexit

cd web/frontend

echo "VITE_BYTESCALE_API_KEY=$PUBLIC_BYTESCALE_API_KEY" > .env

npm install -g pnpm

pnpm install --frozen-lockfile

pnpm run build

cd ../../

python -m pip install --upgrade pip==24.3.1

pip install -r requirements.txt

python web/manage.py collectstatic --no-input

# python web/manage.py migrate

python web/manage.py clear_cache

# cd web && python -m gunicorn web.asgi:application -k uvicorn.workers.UvicornWorker --log-level debug
