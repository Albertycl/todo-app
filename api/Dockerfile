FROM docker.io/library/python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY *.py ./
ENV PROMETHEUS_MULTIPROC_DIR=/tmp
USER 10001
CMD ["gunicorn", "-b", "0.0.0.0:8000", "-w", "2", "--threads", "4", "--access-logfile", "-", "--no-control-socket", "app:app"]