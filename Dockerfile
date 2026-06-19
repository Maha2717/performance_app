FROM python:3.10-slim

WORKDIR /tnq/data/Projects/AI-ML/week_37/student_performance_app

COPY . .

RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 7890
EXPOSE 8000

CMD ["python3", "app.py"]
