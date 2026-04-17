import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score

# Load dataset
data = pd.read_csv("dataset/Metro_Interstate_Traffic_Volume.csv")

# Convert date_time to datetime
data['date_time'] = pd.to_datetime(data['date_time'])

# Create useful features
data['hour'] = data['date_time'].dt.hour
data['day'] = data['date_time'].dt.dayofweek
data['month'] = data['date_time'].dt.month

# Select important columns
data = data[['temp','rain_1h','snow_1h','clouds_all','hour','day','month','traffic_volume']]

# Remove missing values
data = data.dropna()

# Input features
X = data[['temp','rain_1h','snow_1h','clouds_all','hour','day','month']]

# Target
y = data['traffic_volume']

# Train test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2
)

# Model
model = RandomForestRegressor(
    n_estimators=120,
    random_state=42,
    n_jobs=-1
)

# Train
model.fit(X_train, y_train)

# Predict
pred = model.predict(X_test)

# Accuracy
accuracy = r2_score(y_test, pred)

print("Traffic Prediction Model Accuracy:", round(accuracy,3))