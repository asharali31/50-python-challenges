# Import necessary libraries
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Load the dataset
data = pd.read_csv('employee_salaries.csv')

# Prepare the data
X = data[["YearsExperience"]]
y = data[["Salary"]]

# Create and train the model
model = LinearRegression()
model.fit(X, y)

data["PredictedSalary"] = model.predict(X)

print("Model Coefficient (slope):", round(model.coef_[0][0], 2))
print("Model Intercept (base salary):", round(model.intercept_[0], 2))

# Visualize the results
plt.scatter(X, y, color='blue', label='Actual Data')
plt.plot(X, data["PredictedSalary"], color='red', label='Regression Line')
plt.title('Salary vs Years of Experience')
plt.xlabel('Years of Experience')
plt.ylabel('Salary')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show() 