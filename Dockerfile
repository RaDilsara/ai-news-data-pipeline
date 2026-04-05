# Use a lightweight Python version
FROM python:3.9-slim

# Set the working directory inside the container
WORKDIR /app

# Copy our requirements and install them
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy our script and credentials into the container
COPY ingest.py .
COPY credentials.json .

# The command to run when the container starts
CMD ["python", "ingest.py"]