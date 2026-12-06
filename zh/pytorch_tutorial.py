import marimo

__generated_with = "0.25.2"
app = marimo.App(width="full")


@app.cell
def _():
    import polars as pl
    from datetime import date
    import torch
    import marimo as mo

    # https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page
    return date, mo, pl, torch


@app.cell
def _(date, pl):
    # 3 days, 12 tw0-hour slots - in each slot we have the first ride, standard rate, paid by card, 0.5 to 15 miles and its only the fare. no tip or tolls.

    # 1. Define target dates as a list of date objects (much faster than string comparisons)
    date_column = "tpep_pickup_datetime"
    target_numeric_col = "fare_amount"  
    target_dates = [date(2024, 1, 8), date(2024, 1, 10), date(2024, 1, 13)]

    # 2. Optimized Eager Dataframe Pipeline
    df = (
        pl.read_parquet("https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2024-01.parquet")
        .filter(
            pl.col(date_column).dt.date().is_in(target_dates),
            pl.col("RatecodeID") == 1,
            pl.col("payment_type") == 1,
            pl.col("trip_distance").is_between(0.5, 15)
        )
        .sort(date_column)
        .group_by_dynamic(
            index_column=date_column,
            every="2h",
            period="2h",
            closed="left"
        )
        # Optimization: Only extract the first value for our precise metric column
        .agg(pl.col(target_numeric_col).first())
        .sort(date_column)
    )
    return df, target_numeric_col


@app.cell
def _(df):
    df
    return


@app.cell
def _(df, target_numeric_col, torch):
    # how do we hold these tensors
    days = ["Mon", "Wed", "Sat"]

    # 3. Direct zero-copy mapping into your deep learning grid shape
    flat_array = df.get_column(target_numeric_col).to_numpy()
    fares = torch.from_numpy(flat_array).view(3, 12).float()
    return (fares,)


@app.cell
def _(fares):
    fares
    return


@app.cell
def _(fares):
    # dim0 = rows, dim1 = columns, so 3 rows and 12 columns - this example each row represents a full day of tracking and dim1 is the feature sequence timeline.
    print(fares.shape)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ### 1) Tensors
    A tenor is grid of numberd and it's shape says how many are along each dim
    """)
    return


@app.cell
def _(mo):
    mo.image(src="./assets/building_a_tensor_from_a_shape_or_a_range.png")
    return


@app.cell
def _(torch):
    torch.zeros(2, 3)
    return


@app.cell
def _(torch):
    torch.ones(2, 3)
    return


@app.cell
def _(torch):
    # a tuple, the shape and then the value
    torch.full((2, 3), 7)
    return


@app.cell
def _(torch):
    # 1s on the diagonal
    torch.eye(4)
    return


@app.cell
def _(torch):
    # draw each random from 0 to 1
    torch.rand(2,3)
    return


@app.cell
def _(torch):
    # draw each random, around 0 from a bell curve
    torch.randn(2,3)
    return


@app.cell
def _(torch):
    torch.arange(12)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### 2) Tensor operations
    """)
    return


@app.cell
def _(mo):
    mo.image(src="./assets/tensor_operations.png")
    return


@app.cell
def _(fares):
    print(fares[0]) # mondays rides, row 0 - shape (12,)
    print(fares[:,6]) # the noon rides everyday - ':' is the whole axis
    print(fares[:, :3]) # midnight to 6am: slots 0, 1, 2 -  shape (3, 3)
    return


@app.cell
def _(fares, torch):
    # which rides cost more than $30 and where?
    pricey = fares > 30
    print(fares[pricey])
    print(torch.where(pricey, 30.0, fares)) # it puts 30 where the mask is True
    return


@app.cell
def _(fares):
    # what is the average fare each day?
    print(fares.mean(dim=0).shape) # mean(dim): averages that axis away - the dim you pass is the one that gets aggregated away.
    return


@app.cell
def _(fares):
    print(fares.mean(dim=1)) # dim=1: the slots go, one per day - averages each of the 12 fares a day to 1 number (3,)
    return


@app.cell
def _(fares):
    # what was the priciest ride each day?
    priciest = fares.max(dim=1)
    print(priciest.values, priciest.indices) # the largest, and where it sits
    return


@app.cell
def _(fares):
    # 3 priciest rides each day?
    top3 = fares.topk(3, dim=1) # k largest, sorted
    print(top3.indices)
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
