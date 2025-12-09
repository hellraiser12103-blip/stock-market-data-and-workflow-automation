import pandas as pd
import math
import plotly.graph_objects as go

# === Load Data ===
df = pd.read_csv(r"C:\Users\asus\Desktop\STOCK AUTOMATION\banknifty_daily_close.csv")
df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)
df.set_index('Date', inplace=True)

close_prices = df['Close'].dropna()

# ✅ Use only 10 rows for testing
close_prices = close_prices.head(10)

# === P&F CONFIG ===
box_percent = 1.0
reversal_boxes = 3
box_size = (box_percent / 100.0) * close_prices.iloc[0]

# === Build P&F Columns ===
columns = []
current_col = []
current_trend = None
last_box = None

for close in close_prices:
    box = math.floor(close / box_size)

    if last_box is None:
        current_col = [box]
        current_trend = "X"
        last_box = box
        continue

    if current_trend == "X":
        if box > last_box:
            current_col.extend(range(last_box + 1, box + 1))
            last_box = box
        elif box <= last_box - reversal_boxes:
            columns.append(("X", current_col))
            current_col = list(range(last_box - 1, box - 1, -1))
            current_trend = "O"
            last_box = box
    elif current_trend == "O":
        if box < last_box:
            current_col.extend(range(last_box - 1, box - 1, -1))
            last_box = box
        elif box >= last_box + reversal_boxes:
            columns.append(("O", current_col))
            current_col = list(range(last_box + 1, box + 1))
            current_trend = "X"
            last_box = box

columns.append((current_trend, current_col))

# === Prepare Scatter Data ===
x_coords_X, y_coords_X = [], []
x_coords_O, y_coords_O = [], []

x = 0
for trend, boxes in columns:
    for b in boxes:
        if trend == "X":
            x_coords_X.append(x)
            y_coords_X.append(b * box_size)
        else:
            x_coords_O.append(x)
            y_coords_O.append(b * box_size)
    x += 1

# === Plot ===
fig = go.Figure()
fig.add_trace(go.Scatter(x=x_coords_X, y=y_coords_X, mode='markers',
                         marker=dict(color="green", symbol="x", size=10),
                         name="X"))
fig.add_trace(go.Scatter(x=x_coords_O, y=y_coords_O, mode='markers',
                         marker=dict(color="red", symbol="circle-open", size=10),
                         name="O"))

fig.update_layout(
    title=f"Bank Nifty P&F Chart (10 Data Points, {box_percent}% Box, {reversal_boxes}-Box Reversal)",
    xaxis_title="Column",
    yaxis_title="Price",
    template="plotly_white"
)

fig.show()
