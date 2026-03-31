FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt update && apt install -y \
    asterisk \
    asterisk-config \
    asterisk-core-sounds-en \
    asterisk-core-sounds-en-wav \
    asterisk-moh-opsound-wav \
    && apt clean

# Copy default configs (will be overridden by volumes anyway)
COPY config/pjsip.conf /etc/asterisk/pjsip.conf
COPY config/extensions.conf /etc/asterisk/extensions.conf

# Expose SIP + RTP
EXPOSE 5060/udp
EXPOSE 10000-20000/udp

CMD ["asterisk", "-f", "-vvv"]