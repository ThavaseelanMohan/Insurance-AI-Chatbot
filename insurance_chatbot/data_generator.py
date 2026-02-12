import pandas as pd
import numpy as np
import os

os.makedirs("data", exist_ok=True)

# Underwriting dataset
underwriting_data = pd.DataFrame({
    "age": np.random.randint(18, 70, 200),
    "bmi": np.random.uniform(18, 40, 200),
    "smoker": np.random.choice([0, 1], 200),
    "diabetes": np.random.choice([0, 1], 200),
    "risk_level": np.random.choice(["Low", "Medium", "High"], 200)
})

underwriting_data.to_csv("data/underwriting_data.csv", index=False)

# Claims dataset
claims_data = pd.DataFrame({
    "claim_amount": np.random.randint(5000, 500000, 200),
    "hospital_days": np.random.randint(1, 30, 200),
    "pre_existing": np.random.choice([0, 1], 200),
    "approved": np.random.choice([0, 1], 200)
})

claims_data.to_csv("data/claims_data.csv", index=False)

print("Sample datasets created.")
