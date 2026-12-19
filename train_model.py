import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

# 1. Load dataset
data = pd.read_csv("crop_yield.csv")

# 2. Select input columns and output column
features = [
    "crop",
    "rainfall_mm",
    "avg_temp_c",
    "soil_ph",
    "area_hectares"
]

target = "yield_ton_per_hectare"

X = data[features]
y = data[target]

# 3. Convert crop names into numbers
preprocessor = ColumnTransformer([
    ("crop_encoder",
     OneHotEncoder(handle_unknown="ignore"),
     ["crop"])
], remainder="passthrough")

# 4. Create the machine learning model
model = Pipeline([
    ("preprocessor", preprocessor),
    ("regressor", RandomForestRegressor(
        n_estimators=100,
        random_state=42
    ))
])

# 5. Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 6. Train the model
model.fit(X_train, y_train)

# 7. Check model performance
predictions = model.predict(X_test)

print("Mean Absolute Error:",
      mean_absolute_error(y_test, predictions))

print("R2 Score:", r2_score(y_test, predictions))

# 8. Save the trained model
joblib.dump(model, "crop_model.pkl")

print("Model trained and saved successfully!")