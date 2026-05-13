import pandas as pd
from sklearn.linear_model import LinearRegression

file_path = 'TRAIN2.xlsx'
df = pd.read_excel(file_path)

X = df[['midterm']].values
y = df['final'].values

model = LinearRegression()
model.fit(X, y)

W = model.coef_[0]
b = model.intercept_

print(W,b)