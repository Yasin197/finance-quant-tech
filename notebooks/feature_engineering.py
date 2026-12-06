import marimo

__generated_with = "0.23.13"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell
def _():
    import seaborn as sns
    import matplotlib.pyplot as plt
    import pandas as pd
    import numpy as np

    return np, pd, plt, sns


@app.cell
def _():
    # what should be the feature
    # what should be the target
    # why is it hard to predict future price
    # what should we predict instead
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Example of noisy data
    - no patterns, linear line or polynomial function to fit to, risks models over fitting to data
    """)
    return


@app.cell
def _(mo, np, pd):
    url = 'https://drive.google.com/uc?export=download&id=1qnX9GpiL5Ii1FEnHTIAzWnxNejWnilKp'
    df = pd.read_csv(url, parse_dates=["open_time"], index_col='open_time')

    df['close_log_return'] = np.log(df['close']/df['close'].shift())
    df['close_log_return_lag_1'] = df['close_log_return'].shift()
    mo.ui.table(df,show_column_summaries=False,show_data_types=False)
    return (df,)


@app.cell
def _(df, plt, sns):
    data = df.dropna()[['close_log_return', 'close_log_return_lag_1']]

    sns.scatterplot(
        data=data,
        x='close_log_return_lag_1',
        y='close_log_return',
        s=30,
        alpha=0.5
    )

    plt.xlabel("Lag-1 Return")
    plt.ylabel("Return")
    plt.title("Return vs Lag-1 Return")
    plt.show()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    What should we predict?
    1. Price
    2. Price Movement (Delta, Return, Log Return)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    If I only give you today's price for Google. $329.14. What is the future price tomorrow of Google?

    Example - using linear regression model:

    **$w \cdot P_t + b = P_{t+1}$**

    Expectation of tomorrows price is conditioned on todays price:

    **$E[ P_{t+1} |  P_{t}] = w \cdot P_{t} + b$**
    """)
    return


@app.cell
def _():
    def model(weight, price, bias):
        return weight * price + bias

    weight = 1.1
    bias = -5
    price = 329.14

    model(weight, price, bias)
    return bias, model, weight


@app.cell
def _(bias, model, pd, weight):
    prices = [100,150,125,170,150]
    # clip first index and add new price at the end
    prices_tomorrow = prices[1:] + [160]
    y_hat = [model(weight, bias, price) for price in prices]
    data1 = pd.DataFrame({'price_today': prices, 'price_tomorrow': prices_tomorrow,'y_hat':y_hat})

    data1
    return (data1,)


@app.cell
def _(data1, np):
    data1['price_delta'] = data1['price_tomorrow'] - data1['price_today']
    data1['y_hat_delta'] = data1['y_hat'] - data1['price_today']
    data1['won'] = np.sign(data1['price_delta']) == np.sign(data1['y_hat_delta'])
    data1
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Lesson 1: Don't predict price, predict price movement**

    $P_t - P_{t-1} = \Delta P_{t}$

    - _make a predicition of the future price movement based on the current price movement x weight + bias_

    $w * \Delta P_{t} + b = \Delta P_{t+1}$

    **Revised Model:**

    - expected future price movement given the current price movement

    $E[ \Delta P_{t+1} | \Delta P_{t}] = w \cdot \Delta P_{t} + b$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Now using price deltas we can model 2 trading dynamics such as:
    - Momentum
    - Mean Reversion
    """)
    return


@app.cell
def _():
    # Model Momentum
    _w = 0.5
    _b = 0.75

    _w * 10.0 + _b
    return


@app.cell
def _():
    # Model Mean Reversion
    _w = -0.5
    _b = 0.75

    print(_w * 10.0 + _b)

    # other way
    print(_w * -5.0 + _b)
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
