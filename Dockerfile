FROM ubuntu:22.04

RUN apt-get update && \
    apt-get install -y poppler-utils python3 python3-pip && \
    apt-get clean

WORKDIR /app

COPY app.py .

RUN pip install flask

CMD ["python3", "app.py"]