#!/bin/sh

set -eu

if [ "${1:-}" = "issue" ]; then
  shift
  : "${PROJECT_DOMAIN:?PROJECT_DOMAIN is not set}"

  exec certbot certonly --webroot -w /var/www/certbot \
    --non-interactive --agree-tos \
    --register-unsafely-without-email \
    --cert-name "$PROJECT_DOMAIN" \
    -d "$PROJECT_DOMAIN" "$@"
fi

if [ "$#" -gt 0 ]; then
  exec certbot "$@"
fi

trap 'exit 0' TERM INT

while :; do
  certbot renew --webroot -w /var/www/certbot --quiet
  sleep 12h &
  wait $!
done
