#!/usr/bin/env bash
# Exit on error
set -o errexit

cd web
celery -A web worker --loglevel=info --concurrency=2 --beat