# Use an official Python runtime as a parent image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy the current directory contents into the container
COPY . .

# Install dependencies
RUN pip install flask redis

# Expose port 5000
EXPOSE 5000

# Run the app
CMD ["python", "app.py"]
