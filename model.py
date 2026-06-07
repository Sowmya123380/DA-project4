from sklearn.linear_model import LogisticRegression
import numpy as np

X = np.array([
    [20,0],
    [30,0],
    [40,0],
    [60,1],
    [80,1],
    [90,1]
])

y = np.array([0,0,0,1,1,1])

model = LogisticRegression()
model.fit(X,y)

def predict_result(marks, attendance):
    prediction = model.predict([[marks, attendance]])

    if prediction[0] == 1:
        return "Pass"
    else:
        return "Fail"