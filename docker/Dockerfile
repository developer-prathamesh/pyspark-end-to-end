FROM spark:3.5.0-scala2.12-java17-ubuntu

WORKDIR /app

COPY app/job.py /app/job.py

CMD ["spark-submit", "/app/job.py"]
