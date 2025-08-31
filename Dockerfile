# Dockerfile para app Streamlit con SQLite
FROM python:3.11-slim

WORKDIR /app

COPY . /app

RUN pip install --no-cache-dir streamlit

EXPOSE 8080

CMD ["streamlit", "run", "app.py", "--server.port=8080", "--server.address=0.0.0.0"]
