import marimo

__generated_with = "0.26.1"
app = marimo.App(width="full")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell
def _():
    import torch

    return (torch,)


@app.cell
def _(torch):
    print(torch.__version__)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    - master element-wise arithmetic, comparison filtering, value clamping, and reduction operations in PyTorch
    - filter tensors with boolean masks
    - understand why inplace edits can break training loops
    - extract class predictions and confidence scores using tensor reductions like argmax, max, sum, and mean
    - we dive into PyTorch's automatic differentiation engine to reveal how in-place operations mutate memory addresses, corrupt computation graphs, and trigger autograd RuntimeError failures during backward passes

    ✦ How do element-wise operations differ from matrix multiplication in PyTorch?
    ✦ Why do in-place tensor operations break autograd gradient tracking during training?
    ✦ How can boolean masks filter high-confidence tensor scores without Python loops?
    ✦ What is the proper way to extract predictions using argmax and max along dimension axes?
    - what is reverse-mode automatic differentiation (vector-Jacobian products)
    """)


@app.cell
def _(torch):
    # two example tensors
    a = torch.tensor([1.0, 2.0, 3.0, 4.0])
    b = torch.tensor([10.0, 20.0, 30.0, 40.0])
    return a, b


@app.cell
def _(a, b, torch):
    # addition - 2 styles
    add_operator = a + b
    add_function = torch.add(a, b)
    print(add_operator, add_function)


@app.cell
def _(a, b, torch):
    # subtraction - 2 styles
    sub_operator = a - b
    sub_function = torch.sub(a, b)
    print(sub_operator, sub_function)


@app.cell
def _(a, b, torch):
    # multiplication - 2 styles
    mul_operator = a * b
    mul_function = torch.mul(a, b)
    print(mul_operator, mul_function)


@app.cell
def _(a, b, torch):
    # division - 2 styles
    div_operator = b / a
    div_function = torch.div(b, a)
    print(div_operator, div_function)


@app.cell
def _(a, torch):
    # powers - raise each element to an exponent
    power_operator = a ** 2
    power_function = torch.pow(a, 2)
    print(power_operator, power_function)


@app.cell
def _(torch):
    # create a mixed-sign tensor
    c = torch.tensor([-3.0, -1.0, 0.0, 2.0, 5.0])

    # abs value
    abs_result = torch.abs(c)
    print(abs_result)

    # clamping - forces every element to stay inside a range, its extremly common in training loops. when gradients become very large you can use clamp to keep them from exploding
    clamp_result = torch.clamp(c, min=-1.0, max = 2.0)
    print(clamp_result)


@app.cell
def _(torch):
    # comparisons unlock boolean tensors for a technique called masking - letting you select, filter or zero out values instead of a loop.
    scores = torch.tensor([0.2, 0.8, 0.5, 0.9, 0.1, 0.6])

    # comparison
    threshold = 0.5
    mask = scores > threshold
    print(mask)

    # apply then mask to filter values, you can also mask with adding 0 back into elements

    high_conf = scores[mask]
    print(high_conf)


@app.cell
def _(torch):
    # in-place add , original data is permementaly overidden in memory
    x = torch.tensor([1.0, 2.0, 3.0])
    print(x)

    x.add_(10.0)
    print(x)


@app.cell
def _(torch):
    # never use inplace operations on tensors that requires_grad=True. you will erase the evidence auto grad needs for the job. these operations are only safe and useful when you update outside a computation graph

    # safe out-of-place on tracked tensor
    y = torch.tensor([2.0, 4.0], requires_grad=True)
    z = y * 3 # out-of-place - creates new tensor z
    z.sum().backward() # compute grdients through z back to y. You need a scalar to call `backward()` without arguments because PyTorch uses reverse-mode automatic differentiation (vector-Jacobian products), which requires a single starting gradient to propagate backward through the computation graph.
    print(y.grad)


@app.cell
def _(torch):
    # clone before mutating in-place
    original = torch.tensor([1.0, 2.0, 3.0, 4.0])
    temp = original.clone() # new tensor, seperate memory
    temp.add_(100.0)

    print(original)
    print()
    print(temp)


@app.cell
def _(torch):
    # fake batch of class scores

    # shape: 4 samples, 3 classes, each row is 1 sample from our class, each column is 1 class
    logits = torch.tensor([
        [2.1, 0.3, 1.5],
        [0.4, 3.2, 1.1],
        [1.8, 0.9, 2.7],
        [0.1, 0.5, 4.1],
    ])

    # gloabl reductions - all elements, usefull for logging training statistics, enables backpropagation
    total = logits.sum()
    average = logits.mean()
    print(total)
    print(average)

    # per-row reductions using dim=1 which is along the rows
    row_max, _ = logits.max(dim=1) # this returns 2 things so we use _ to unpack. this disgards the indicies
    row_mean   = logits.mean(dim=1)
    print(row_max)
    print(row_mean)
    return (logits,)


@app.cell
def _(logits):
    # predictied class per sample - based on logit it will show column position in each row
    predicted_classes = logits.argmax(dim=1)
    print(predicted_classes)


@app.cell
def _(logits):
    # confidence and predicition together - this is the python idiomatic way to get both at once
    confidence, predicted = logits.max(dim=1)
    print(confidence)
    print(predicted)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Given a tensor of shape (6, 4) — six samples, four classes — write three lines of code:
    1. Predicted class per sample using argmax.
    2. Confidence score per sample using max.
    3. The count of samples where the confidence exceeds 3.0 using a comparison and sum.
    """)


@app.cell
def _(torch):
    # checkpoint batch - 6 samples, 4 classes
    torch.manual_seed(0)
    batch = torch.randn(6, 4) * 2 # we multiply by 2 to scale the range

    # 1. predicted class per sample
    pred = batch.argmax(dim=1)
    print(pred)


    # 2. - confidence per sample
    conf, _ = batch.max(dim=1)
    print(conf)

    # 3. - count high-confidence samples
    high_conf_count = (conf > 3.0).sum()
    print(high_conf_count) # final result is a scalar


if __name__ == "__main__":
    app.run()
