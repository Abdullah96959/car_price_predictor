import pandas as pd from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

data = { “year”: [2010, 2012, 2015, 2018, 2020, 2021, 2017],
“kilometers”: [150000, 120000, 90000, 60000, 30000, 20000, 70000],
“engine”: [1600, 1800, 2000, 1600, 1500, 2000, 1800], “price”: [7000,
8500, 11000, 14000, 18000, 20000, 13000] }

df = pd.DataFrame(data)

X = df[[“year”, “kilometers”, “engine”]] y = df[“price”]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2,
random_state=1)

model = LinearRegression() model.fit(X_train, y_train)

print(“— Enter vehicle information —”)

year = int(input(“Enter the year of manufacture:”)) kilometers =
int(input(“enter the car kilometers (km):”)) engine = int(input(“Enter
the engine size (CC):”))

new_car = pd.DataFrame({ “year”: [year], “kilometers”: [kilometers],
“engine”: [engine] })

predicted_price = model.predict(new_car)

print(“————————————-”) print(“the expected price of the car is:”,
round(predicted_price[0], 2), “dollers”) print(“————————————-”)
