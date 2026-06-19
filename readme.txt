

# Student Performance Prediction App with Monitoring

## Project Objective

This project predicts a student's final exam score based on the following inputs:

- Study Hours
- Previous Score
- Sleep Hours

The project includes:

- Machine Learning model training
- Gradio web application
- Prediction logging
- Monitoring dashboard
- Prometheus metrics
- Grafana dashboard
- Docker containerisation

---

## Project Structure

```text
student_performance_app/
├── app.py
├── train.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── prometheus.yml
├── README.md
├── data/
│   └── student_scores.csv
├── model/
│   └── model.pkl
└── logs.txt



Model Training
The model is trained using Linear Regression.
Input features:
    • StudyHours 
    • PreviousScore 
    • SleepHours 
Target column:
    • FinalScore 
To train the model:

========================================
python3 train.py
========================================

The trained model is saved as:
model/model.pkl

Run the Application Locally
To run the Gradio app:
python3 app.py

Open the application:
http://localhost:7890

Prometheus metrics are available at:
http://localhost:8000

Run Using Docker
Build Docker image:
docker build -t student-performance-app .

Run Docker container:
docker run -p 7890:7890 -p 8000:8000 student-performance-app

Run Using Docker Compose
To run the full setup with Student App, Prometheus, and Grafana:
docker compose up --build

Application URL:
http://localhost:7890

Prometheus URL:
http://localhost:9090

Grafana URL:
http://localhost:3000

Monitoring Implementation
The app stores each prediction in logs.txt.
Each log entry contains:
    • Timestamp 
    • StudyHours 
    • PreviousScore 
    • SleepHours 
    • PredictedScore 
The app also exposes Prometheus metrics:
student_prediction_requests_total
student_average_prediction_score
student_prediction_latency_seconds_count

Grafana Dashboard
Grafana dashboard contains the following panels:
    1. Total Prediction Requests 
    2. Average Prediction Score 
    3. Prediction Latency Count 

Assumptions and Limitations
    • Linear Regression is used as required. 
    • The prediction result depends on the sample dataset. 
    • Logs are stored in a local text file. 
    • Metrics reset when the container restarts. 

