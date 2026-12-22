FROM python:3.11-slim

WORKDIR /app

COPY main.py client.py ./

ENV HOST=0.0.0.0
ENV PORT=8765
ENV LOG_FILE=/app/logs/service.log

RUN mkdir -p /app/logs

EXPOSE 8765

CMD ["python", "main.py"]
