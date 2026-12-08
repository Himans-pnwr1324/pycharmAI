import numpy as np
import pandas as pd
from sklearn.linear_model import Perceptron
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import StandardScaler
from mlxtend.plotting import plot_decision_regions
import matplotlib.pyplot as plt

data = {
    'CGPA': [6.5, 7.2, 8.1, 5.8, 7.8, 6.0, 8.5, 7.0, 6.8, 8.0,
             5.5, 7.5, 9.0, 6.3, 7.9, 5.0, 8.3, 6.7, 7.4, 8.7],
    'Resume_Score': [60, 75, 85, 50, 80, 55, 90, 70, 65, 88,
                     45, 78, 95, 58, 82, 40, 87, 62, 72, 92],
    'Placed': [0, 1, 1, 0, 1, 0, 1, 1, 0, 1,
               0, 1, 1, 0, 1, 0, 1, 0, 1, 1]
}

df = pd.DataFrame(data)
X = df[['CGPA','Resume_Score']].values
y = df['Placed'].values

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size= 0.3, random_state= 42)

sc=  StandardScaler()
X_train = sc.fit_transform(X_train)
X_test = sc.transform(X_test)

model = Perceptron()
model.fit(X_train,y_train)

y_pred = model.predict(X_test)

print(f"Accuray Score : {accuracy_score(y_test,y_pred):.2f}")
print(f"Bias: {model.intercept_[0]:.4f}")
print(f"CGPA weight: {model.coef_[0][0]:.4f}")
print(f"Resume Weight : {model.coef_[0][1]:.4f}")

plt.figure(figsize= (10,6))
plot_decision_regions(X_train,y_train,clf = model,legend= 2)
plt.xlabel('CGPA')
plt.ylabel("Resume Score")
plt.title("Decision  Boundary")
plt.show()