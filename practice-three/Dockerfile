FROM busybox:1.37
COPY initial.sh /initial.sh
COPY test.sh /test.sh
WORKDIR /
ENTRYPOINT ["/bin/sh", "-c", "if [ $# -eq 0 ]; then exec /bin/sh /initial.sh; else exec \"$@\"; fi", "--"]
