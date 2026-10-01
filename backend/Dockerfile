# 1. Base image
FROM python:3.12-slim

# 2. Working directory inside container
WORKDIR /app

# 3. Copy dependency file
COPY requirements.txt .

# 4. Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy project source code
COPY . .

# 6. Tell Docker which port the application uses
EXPOSE 8000

# 7. Start the application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]