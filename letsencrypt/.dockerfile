FROM certbot/certbot:latest

COPY entrypoint.sh /entrypoint.sh
RUN chmod 755 /entrypoint.sh

ENTRYPOINT ["/bin/sh", "/entrypoint.sh"]
