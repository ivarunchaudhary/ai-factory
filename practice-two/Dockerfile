FROM busybox:1.37
WORKDIR /app
COPY tally.sh run.sh /app/
RUN chmod 755 /app/tally.sh /app/run.sh
ENTRYPOINT ["/app/run.sh"]
