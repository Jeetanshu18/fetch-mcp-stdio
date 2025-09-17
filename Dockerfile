FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Copy server code (no external dependencies needed)
COPY server.py .
COPY requirements.txt .

RUN pip install -r requirements.txt

# Run the simple server
CMD ["python3", "server.py"]