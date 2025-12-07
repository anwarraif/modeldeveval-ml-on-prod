from dataloader import load_pickle
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

train_data = load_pickle(os.path.join(DATA_DIR, "train_data.pickle"))
test_data = load_pickle(os.path.join(DATA_DIR, "test_data.pickle"))

train_x = train_data['x']
train_y = train_data['y'] # actual data train

test_x = test_data['x']
test_y = test_data['y'] # actual data test

# Instantiate and train the Logistic Regression model
model = LogisticRegression(max_iter=1000)  # Increase max_iter if the default converges too slowly
model.fit(train_x, train_y)

# Predict the labels for the test set
predicted_y = model.predict(test_x)

# Print the classification report
report = classification_report(test_y, predicted_y)
print(report)