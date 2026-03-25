import pandas as pd
from sklearn.linear_model import LinearRegression
import tkinter as tk

# ----------------------------
# LOAD DATASET
# ----------------------------
data = pd.read_csv("train.csv")

# Convert date
data['date'] = pd.to_datetime(data['date'])
data['day'] = data['date'].dt.day
data['month'] = data['date'].dt.month
data['year'] = data['date'].dt.year

# Encode store_name
data['store_code'] = data['store_name'].astype('category').cat.codes

# Features & Target
X = data[['store_code', 'item_id', 'price', 'day', 'month', 'year']]
y = data['sales']

# Train model
model = LinearRegression()
model.fit(X, y)

# ----------------------------
# DICTIONARIES
# ----------------------------
store_dict = dict(zip(data['store_name'], data['store_code']))
item_dict = dict(zip(data['item_name'], data['item_id']))

store_list = sorted(data['store_name'].unique())
item_list = sorted(data['item_name'].unique())

# Unit info dictionary
unit_dict = {
    "Milk": "1 unit = 500 ml",
    "Bread": "1 unit = 1 packet",
    "Rice": "1 unit = 1 kg",
    "Sugar": "1 unit = 1 kg",
    "Oil": "1 unit = 500 ml",
    "Biscuits": "1 unit = 1 packet",
    "Tea": "1 unit = 250 g",
    "Soap": "1 unit = 1 bar",
    "Shampoo": "1 unit = 100 ml",
    "Salt": "1 unit = 1 kg",
    "Dal": "1 unit = 1 kg",
    "Atta": "1 unit = 1 kg"
}

# ----------------------------
# FUNCTIONS
# ----------------------------

def update_unit(*args):
    item_name = selected_item.get()
    unit_label.config(text=unit_dict.get(item_name, ""))


def predict_stock():
    store_name = selected_store.get()
    store = store_dict[store_name]

    item_name = selected_item.get()
    item = item_dict[item_name]

    price = float(entry_price.get())

    day = int(selected_day.get())
    month = int(selected_month.get())
    year = int(selected_year.get())

    # DataFrame for prediction (fix warning)
    input_data = pd.DataFrame(
        [[store, item, price, day, month, year]],
        columns=['store_code', 'item_id', 'price', 'day', 'month', 'year']
    )

    prediction = model.predict(input_data)

    result_label.config(
        text=f"Store: {store_name}\nProduct: {item_name}\nDate: {day}-{month}-{year}\nPredicted Stock: {int(prediction[0])} units"
    )


# ----------------------------
# GUI DESIGN
# ----------------------------
root = tk.Tk()
root.title("Stock Prediction System")
root.geometry("400x550")

# STORE
tk.Label(root, text="Select Store").pack()
selected_store = tk.StringVar(root)
selected_store.set(store_list[0])
tk.OptionMenu(root, selected_store, *store_list).pack()

# ITEM
tk.Label(root, text="Select Product").pack()
selected_item = tk.StringVar(root)
selected_item.set(item_list[0])
tk.OptionMenu(root, selected_item, *item_list).pack()

# UNIT INFO
unit_label = tk.Label(root, text="", fg="blue")
unit_label.pack()

selected_item.trace('w', update_unit)
update_unit()

# PRICE
tk.Label(root, text="Price").pack()
entry_price = tk.Entry(root)
entry_price.pack()

# ----------------------------
# DATE DROPDOWNS
# ----------------------------

# DAY
tk.Label(root, text="Day").pack()
day_list = list(range(1, 32))
selected_day = tk.StringVar(root)
selected_day.set(day_list[0])
tk.OptionMenu(root, selected_day, *day_list).pack()

# MONTH
tk.Label(root, text="Month").pack()
month_list = list(range(1, 13))
selected_month = tk.StringVar(root)
selected_month.set(month_list[0])
tk.OptionMenu(root, selected_month, *month_list).pack()

# YEAR (UPTO 2030)
tk.Label(root, text="Year").pack()
year_list = list(range(2026, 2031))
selected_year = tk.StringVar(root)
selected_year.set(year_list[0])
tk.OptionMenu(root, selected_year, *year_list).pack()

# BUTTON
tk.Button(root, text="Predict", command=predict_stock).pack(pady=10)

# RESULT
result_label = tk.Label(root, text="", fg="green")
result_label.pack()

root.mainloop()