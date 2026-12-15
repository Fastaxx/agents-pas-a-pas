FROM alpine:3.22
RUN apk add --no-cache squid
COPY squid.conf domaines-autorises.txt /etc/squid/
USER squid
CMD ["squid", "-N", "-f", "/etc/squid/squid.conf"]
