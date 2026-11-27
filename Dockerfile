# Use an official, lightweight Python 3.12 image
FROM python:3.12-slim

# Set the working directory inside the container
WORKDIR /app

# Copy and install Python dependencies first (improves Docker build caching)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application files into the container
COPY . .

# Document that the container listens on port 5000
EXPOSE 5000

# Command to run the Flask application
CMD ["python", "app.py"]
