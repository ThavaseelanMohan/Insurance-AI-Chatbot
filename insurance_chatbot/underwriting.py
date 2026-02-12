import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from logger_config import logger

class UnderwritingModel:

    def __init__(self):
        self.model = RandomForestClassifier()
        self.train()

    def train(self):
        data = pd.read_csv("data/underwriting_data.csv")
        X = data[["age", "bmi", "smoker", "diabetes"]]
        y = data["risk_level"]
        self.model.fit(X, y)
        logger.info("Underwriting model trained successfully")

    def predict(self, age, bmi, smoker, diabetes):
        prediction = self.model.predict([[age, bmi, smoker, diabetes]])
        logger.info(f"Underwriting prediction: {prediction[0]}")
        return prediction[0]
