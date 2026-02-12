import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from logger_config import logger

class ClaimsModel:

    def __init__(self):
        self.model = RandomForestClassifier()
        self.train()

    def train(self):
        data = pd.read_csv("data/claims_data.csv")
        X = data[["claim_amount", "hospital_days", "pre_existing"]]
        y = data["approved"]
        self.model.fit(X, y)
        logger.info("Claims model trained successfully")

    def predict(self, claim_amount, hospital_days, pre_existing):
        prediction = self.model.predict(
            [[claim_amount, hospital_days, pre_existing]]
        )
        logger.info(f"Claim prediction: {prediction[0]}")
        return "Approved" if prediction[0] == 1 else "Rejected"
