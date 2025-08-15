# Use Python 3.11 slim image for smaller size
FROM python:3.11-slim

# Set metadata
LABEL maintainer="Wordle AI Bot Team"
LABEL description="Wordle AI Game Bot - Intelligent Wordle solver"
LABEL version="1.0.0"

# Set environment variables
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONPATH=/app

# Create non-root user for security
RUN groupadd -r wordleai && useradd -r -g wordleai wordleai

# Set working directory
WORKDIR /app

# Install system dependencies (if needed)
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt* ./
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir requests

# Copy application code
COPY src/ ./src/
COPY tests/ ./tests/
COPY *.py ./
COPY *.md ./
COPY LICENSE ./

# Change ownership to non-root user
RUN chown -R wordleai:wordleai /app

# Switch to non-root user
USER wordleai

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python quick_validation.py || exit 1

# Default command
CMD ["python", "main.py"]

# Alternative commands for different use cases:
# For demo: CMD ["python", "demo.py"]
# For tests: CMD ["python", "run_all_tests.py"]
# For validation: CMD ["python", "final_check.py"]
