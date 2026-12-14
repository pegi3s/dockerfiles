#
#   Copyright 2018-2026 Hugo López-Fernández, Pedro M. Ferreira, Miguel 
#   Reboiro-Jato, Cristina P. Vieira, and Jorge Vieira
#
#   Licensed under the Apache License, Version 2.0 (the "License");
#   you may not use this file except in compliance with the License.
#   You may obtain a copy of the License at
#
#       http://www.apache.org/licenses/LICENSE-2.0
#
#   Unless required by applicable law or agreed to in writing, software
#   distributed under the License is distributed on an "AS IS" BASIS,
#   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
#   See the License for the specific language governing permissions and
#   limitations under the License.
#

FROM ubuntu:24.04

ARG VERSION=2.7.1
ARG COMMIT=298d56873cd3bea5db341720e55046cf663ab84a

ENV LANG=C.UTF-8
ENV LC_ALL=C.UTF-8

RUN apt-get update && apt-get install -y --no-install-recommends \
	ca-certificates \
	fontconfig \
	libasound2t64 \
	libdbus-1-3 \
	libegl1 \
	libfreetype6 \
	libgl1 \
	libglib2.0-0t64 \
	libice6 \
	libnss3 \
	libsm6 \
	libx11-6 \
	libx11-xcb1 \
	libxcomposite1 \
	libxcursor1 \
	libxdamage1 \
	libxext6 \
	libxfixes3 \
	libxi6 \
	libxkbcommon0 \
	libxkbcommon-x11-0 \
	libxcb-cursor0 \
	libxcb-icccm4 \
	libxcb-image0 \
	libxcb-keysyms1 \
	libxcb-randr0 \
	libxcb-render0 \
	libxcb-render-util0 \
	libxcb-shape0 \
	libxcb-xinerama0 \
	libxcb-xkb1 \
	libxrandr2 \
	libxrender1 \
	libxtst6 \
	python3 \
	python3-pip \
	python3-venv \
	&& rm -rf /var/lib/apt/lists/*

RUN python3 -m venv /opt/seqmodeller-venv && \
	/opt/seqmodeller-venv/bin/pip install --no-cache-dir --upgrade pip && \
	/opt/seqmodeller-venv/bin/pip install --no-cache-dir "fastamodeller==1.7.0" && \
	/opt/seqmodeller-venv/bin/pip install --no-cache-dir "https://github.com/Dannyzimmer/SeqModeller/archive/${COMMIT}.tar.gz" && \
	/opt/seqmodeller-venv/bin/python -c "import seqmodeller; assert seqmodeller.__version__ == '${VERSION}', seqmodeller.__version__"

ENV PATH="/opt/seqmodeller-venv/bin:${PATH}"

RUN ln -s /opt/seqmodeller-venv/bin/seqmodeller /usr/local/bin/SeqModeller

RUN mkdir -p /data

WORKDIR /data

ENTRYPOINT ["seqmodeller"]
