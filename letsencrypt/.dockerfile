FROM certbot/certbot:v5.10.0

COPY entrypoint.sh /entrypoint.sh
RUN chmod 755 /entrypoint.sh

ENTRYPOINT ["/bin/sh", "/entrypoint.sh"]
