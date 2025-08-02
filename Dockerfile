# 1. Use a lightweight Python base image
FROM python:3.11-slim

# 2. Set working directory in container
WORKDIR /app

# 3. Copy only requirements first (to leverage Docker cache)
COPY requirements.txt .

# 4. Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy the rest of the project files
COPY . .

# 6. Expose the port Flask runs on
EXPOSE 8000

# 7. Default command to run the Flask app
CMD ["python", "app.py"]
