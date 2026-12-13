FROM busybox:1.37
WORKDIR /app
COPY stock.sh /app/stock.sh
COPY test.sh /app/test.sh
RUN chmod 755 /app/stock.sh /app/test.sh \
 && printf 'v1\n' > /etc/stock-version
ENTRYPOINT ["/bin/sh", "/app/stock.sh"]
