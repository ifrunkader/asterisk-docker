# Dockerfile
FROM ubuntu:22.04

# Avoid interactive prompts during install
ENV DEBIAN_FRONTEND=noninteractive

# Install build dependencies
RUN apt update && apt install -y \
    build-essential \
    wget \
    git \
    libncurses5-dev \
    libssl-dev \
    libxml2-dev \
    libsqlite3-dev \
    uuid-dev \
    libjansson-dev \
    pkg-config \
    python3 \
    libtool \
    libedit-dev \
    bzip2 \
    && apt clean \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /usr/src

# Download latest Asterisk 21 source and extract
RUN wget http://downloads.asterisk.org/pub/telephony/asterisk/asterisk-21-current.tar.gz && \
    tar xvfz asterisk-21-current.tar.gz && \
    rm asterisk-21-current.tar.gz && \
    mv asterisk-21* asterisk

WORKDIR /usr/src/asterisk

# Build & install Asterisk
RUN ./configure && \
    make -j$(nproc) && \
    make install && \
    make samples && \
    make config

# Copy your configs (will be overridden by volumes)
COPY config/pjsip.conf /etc/asterisk/pjsip.conf
COPY config/extensions.conf /etc/asterisk/extensions.conf

# Expose SIP + RTP ports
EXPOSE 5060/udp
EXPOSE 10000-20000/udp

# Start Asterisk in foreground
CMD ["asterisk", "-f", "-vvv"]