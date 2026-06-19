import os 
import time
from datetime import datetime


import gradio as gr
import joblib
import pandas as pd 
from prometheus_client import Counter, Gauge, Histogram, start_http_server



MODEL_PATH = "model/model.pkl"
LOG_FILE = "logs.txt"

prediction_counter = Counter(
    "student_prediction_requests_total",
    "Total number of prediction requests"
)

average_prediction_gauge = Gauge(
    "student_average_prediction_score",
    "Average predicted final score"
)

prediction_latency = Histogram(
    "student_prediction_latency_seconds",
    "Prediction latency in seconds"
)

all_predictions = []

def load_model():
	if not os.path.exists(MODEL_PATH):
		return None
	return joblib.load(MODEL_PATH)

model = load_model()

def write_log(study_hours, previous_score,sleep_hours, predicted_score):
	timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")


	log_line = (
		f"\n{timestamp}, StudyHours={study_hours}, SleepHours={sleep_hours}, PredictedScore={predicted_score}\n" 
		)

	with open(LOG_FILE, "a") as file:
		file.write(log_line)


# def predict_score(study_hours, previous_score, sleep_hours):
# 	if model is None:
# 		return "Model file is missing. Please run train.py"


# 	input_data = pd.DataFrame([
# 		[study_hours, previous_score, sleep_hours]
# 		],
# 		columns = ["StudyHours", "PreviousScore", "SleepHours"]
# 	)

# 	predicted_score = model.predict(input_data)[0]
# 	print(previous_score)

# 	write_log(study_hours, previous_score, sleep_hours, predicted_score)

# 	return f"Predicted Score: {predicted_score: 2f}"

def predict_score(study_hours, previous_score, sleep_hours):
    start_time = time.time()

    if model is None:
        return "Model file missing. Please run python train.py first."

    input_data = pd.DataFrame(
        [[study_hours, previous_score, sleep_hours]],
        columns=["StudyHours", "PreviousScore", "SleepHours"]
    )

    predicted_score = model.predict(input_data)[0]

    prediction_counter.inc()

    all_predictions.append(predicted_score)
    average_score = sum(all_predictions) / len(all_predictions)
    average_prediction_gauge.set(average_score)

    write_log(study_hours, previous_score, sleep_hours, predicted_score)

    latency = time.time() - start_time
    prediction_latency.observe(latency)

    return f"Predicted Final Score: {predicted_score:.2f}"



def monitoring_dashboard():

	if not os.path.exists(LOG_FILE):
		return(
			"Total Prediction: 0",  "Average Predicted Score: 0",  "No logs found: 0", "No alerts")

	with open(LOG_FILE, "r") as file:
		logs = file.readlines()

	total_predictions = len(logs)

	predicted_score = []

	for line in logs:
		if "PredictedScore=" in line:
			score_text = line.strip().split("PredictedScore=")[-1]
			predicted_score.append(float(score_text))

	if predicted_score:
		average_score = sum(predicted_score) / len(predicted_score)
	else:
		average_score = 0

	last_10_logs = "".join(logs[-10:])

	alerts = []

	if model is None:
		alerts.append("Alert: Model file is missing.")

	if average_score > 90:
		alerts.append("Alert: Average predicted score is very high.")

	if average_score < 40 and total_predictions > 0:
		alerts.append("Alert: Average predicted score is very low.")

	if total_predictions == 0:
		alerts.append("Alert: No predictions yet.")

	if not alerts:
		alerts.append("No alerts")

	return (
		f"Total Predictions: {total_predictions}",
		f"Average Predicted Score: {average_score:.2f}",
		last_10_logs,
		"\n".join(alerts)
	)


with gr.Blocks() as app:
	gr.Markdown("# Student Performance Prediction App")

	study_hours = gr.Number(label="Study Hours")
	previous_score = gr.Number(label="Previous Score")
	sleep_hours = gr.Number(label="Sleep Hours")


	predict_button = gr.Button("Predict")
	output = gr.Textbox(label="Prediction Result")

	predict_button.click(fn=predict_score, inputs=[study_hours, previous_score, sleep_hours], outputs=output)

	with gr.Tab("Monitoring Dashboard"):
		refresh_button = gr.Button("Refresh Dashboard")

		total_output = gr.Textbox(label="Total Predictions")
		average_output = gr.Textbox(label="Average Predicted Score")
		logs_output = gr.Textbox(label="Last 10 Log Entries", lines=10)
		alerts_output = gr.Textbox(label="Alerts", lines=5)

		refresh_button.click(
			fn=monitoring_dashboard,
			inputs=[],
			outputs=[
				total_output,
				average_output,
				logs_output,
				alerts_output
			]
		)



if __name__ == "__main__":
	start_http_server(8000)
	app.launch(server_name="0.0.0.0", server_port=7890)