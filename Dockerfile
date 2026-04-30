FROM python:3.9-slim

WORKDIR /app

# Copy requirement and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy all project files
COPY . .

# Run data preprocessing and train the model so the pickle file exists
# (In a real scenario, models might be downloaded from a remote registry or MLflow)
RUN python src/data_preprocessing.py && python src/train.py

# Expose port
EXPOSE 8000

# Start FastAPI server
CMD ["uvicorn", "api.app:app", "--host", "0.0.0.0", "--port", "8000"]
