FROM python:3.15.3-alpine@sha256:13776e2caf0d34b5e76aedb7cec8682d4912b694e2cfda15ec7391124c1d211b

# Add dependencies for the reflink python module
RUN apk update && apk add python3-dev \
    cargo \
    gcc \
    gdal \
    libc-dev \
    libffi-dev \
    && rm -rf /var/cache/apk/*

WORKDIR /src

RUN mkdir -p /beets/library /beets/inbox

COPY . /src
COPY example.config.yaml /root/.config/beets/config.yaml

RUN python -m venv /opt/venv
ENV VIRTUAL_ENV="/opt/venv"
ENV PATH="/opt/venv/bin:${PATH}"

RUN pip install --upgrade pip \
    && pip install uv prek tox \
    && uv sync --active --frozen --group dev --group lint --group test
