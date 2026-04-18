FROM python:3.14-slim

# Set the working directory
WORKDIR /app

# System dependencies mapping to libgl1-mesa-glx for OpenCV
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1-mesa-glx \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Copy dependencies logic
COPY requirements.txt .

# Install Python requirements
RUN pip install --no-cache-dir -r requirements.txt

# Copy application source
COPY . .

# Expose target server port natively
EXPOSE 8000

# Fire the backend through Uvicorn
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
