import pandas as pd

data = {
    'Days_Since_Last_Buy': [2, 5, 30, 45, 3, 60, 7, 90, 10, 25],
    'Total_Spent': [5000, 8000, 2000, 1000, 12000, 500, 7000, 300, 9000, 1500],
    'Will_Buy_Again': [1, 1, 0, 0, 1, 0, 1, 0, 1, 0]
}

df = pd.DataFrame(data)
print(df)
