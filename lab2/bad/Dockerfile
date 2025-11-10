FROM ubuntu:latest

RUN apt-get update \
  && apt-get install -y --no-install-recommends ca-certificates python3 python3.12-venv python3-pip \
  && rm -rf /var/lib/apt/lists/*

WORKDIR /app
ADD . /app

ENV SECRET_KEY="your mom"

ENV VIRTUAL_ENV=/opt/venv
RUN python3 -m venv $VIRTUAL_ENV
ENV PATH="$VIRTUAL_ENV/bin:$PATH"

RUN pip install --no-cache-dir -r requirements.txt

CMD ["python3", "app.py"]