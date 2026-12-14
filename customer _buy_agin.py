import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# 1. Data
data = {
    'Days_Since_Last_Buy': [2, 5, 30, 45, 3, 60, 7, 90, 10, 25],
    'Total_Spent': [5000, 8000, 2000, 1000, 12000, 500, 7000, 300, 9000, 1500],
    'Will_Buy_Again': [1, 1, 0, 0, 1, 0, 1, 0, 1, 0]
}
df = pd.DataFrame(data)

# 2. Training and Testing - Split
X = df[['Days_Since_Last_Buy', 'Total_Spent']]
y = df['Will_Buy_Again']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# 3. Training - Teach the model
model = DecisionTreeClassifier()
model.fit(X_train, y_train)

# 4. Testing + Metrics
y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))
print("Prediction:", y_pred)
print("Real Answer:", list(y_test))