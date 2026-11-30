#!/bin/sh

set -eu

if [ "${1:-}" = "issue" ]; then
  shift
  : "${AMOCRM_HOSTNAME:?AMOCRM_HOSTNAME is not set}"

  exec certbot certonly --webroot -w /var/www/certbot \
    --non-interactive --agree-tos \
    --email "${LETSENCRYPT_ACCOUNT_EMAIL:?LETSENCRYPT_ACCOUNT_EMAIL is not set}" \
    --cert-name "$AMOCRM_HOSTNAME" \
    -d "$AMOCRM_HOSTNAME" "$@"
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
