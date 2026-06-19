import os
import pandas as pd
import joblib

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score


DATA_PATH = "data/student_scores.csv"
MODEL_DIR = "model"
MODEL_PATH = "model/model.pkl"


def train_model():
    # Load dataset
    df = pd.read_csv(DATA_PATH)

    # Input features
    x = df[["StudyHours", "PreviousScore", "SleepHours"]]

    # Target column
    y = df["FinalScore"]

    # 80/20 train-test split
    x_train, x_test, y_train, y_test = train_test_split(
        x,
        y,
        test_size=0.2,
        random_state=42
    )

    # Create Linear Regression model
    model = LinearRegression()

    # Train the model using 80% training data
    model.fit(x_train, y_train)

    # Test the model using 20% testing data
    y_pred = model.predict(x_test)

    # Evaluation metrics
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    # Create model directory if not exists
    os.makedirs(MODEL_DIR, exist_ok=True)

    # Save trained model
    joblib.dump(model, MODEL_PATH)

    print("Model trained successfully")
    print(f"Total records: {len(df)}")
    print(f"Training records: {len(x_train)}")
    print(f"Testing records: {len(x_test)}")
    print(f"Mean Absolute Error: {mae:.2f}")
    print(f"R2 Score: {r2:.2f}")
    print(f"Model saved at: {MODEL_PATH}")


if __name__ == "__main__":
    train_model()