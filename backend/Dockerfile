# Dockerfile for Jarvis Code Execution
# Pre-installed with common packages

FROM python:3.11-slim

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Install common Python packages
RUN pip install --no-cache-dir \
    pygame==2.6.1 \
    numpy==1.26.4 \
    pandas==2.2.0 \
    requests==2.31.0 \
    beautifulsoup4==4.12.3 \
    pillow==10.2.0 \
    matplotlib==3.8.3 \
    selenium==4.18.1 \
    flask==3.0.2 \
    fastapi==0.109.2 \
    opencv-python-headless==4.9.0.80 \
    scikit-learn==1.4.1.post1 \
    tensorflow==2.15.0 \
    torch==2.2.1 \
    transformers==4.38.1

# Set working directory
WORKDIR /app

# Default command
CMD ["python"]