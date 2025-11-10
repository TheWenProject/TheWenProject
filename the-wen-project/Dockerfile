FROM python:3.11-slim
WORKDIR /app
COPY api/requirements.txt worker/requirements.txt ./
RUN pip install --no-cache-dir -r api/requirements.txt && pip install --no-cache-dir -r worker/requirements.txt
COPY . .
EXPOSE 8080
