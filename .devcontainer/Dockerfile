# Self-contained dev/CI image for Tidepool (a graphical EigenScript game).
#
# The hosted release runs the headless suite and the renderer.
# The image includes SDL2 and Xvfb for screenshots and the render oracle.
FROM debian:stable-slim

ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update \
 && apt-get install -y --no-install-recommends \
        build-essential \
        ca-certificates \
        git \
        libpng16-16t64 \
        libsdl2-2.0-0 \
        libsdl2-ttf-2.0-0 \
        fonts-dejavu-core \
        xvfb \
        x11-apps \
        python3 \
        python3-pil \
 && rm -rf /var/lib/apt/lists/*

# Full EigenScript source at a pinned ref; build the hosted release. SDL2 is
# dlopen'd at runtime, so building gfx needs no -dev headers — only libsdl2 to
# *run* it. eigenscript resolves its stdlib relative to the binary (../lib).
# The bolt renderer uses the graphics blend mode and optional line/point alpha.
ARG EIGS_REF=a327a4b3cbda1f56d1eee1cbc7a69b1b2302ac5b
RUN mkdir -p /opt/eigenscript && cd /opt/eigenscript && git init -q \
 && git remote add origin https://github.com/InauguralSystems/EigenScript.git \
 && git fetch -q --depth 1 origin "${EIGS_REF}" && git checkout -q FETCH_HEAD \
 && make -C /opt/eigenscript build CC=gcc

ENV EIGS_DIR=/opt/eigenscript
ENV PATH="/opt/eigenscript/src:${PATH}"
WORKDIR /workspaces/Tidepool
