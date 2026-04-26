FROM python:3.11-slim

#creating a workdirectory
WORKDIR /app

#copy requirements and install dependencies
COPY requirements.txt .

RUN pip install -r requirements.txt

# copying the rest of the code

COPY . .

# exposing the port
EXPOSE 8000

#command to start FASTAPI application
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]





