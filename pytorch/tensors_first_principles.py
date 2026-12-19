import marimo

__generated_with = "0.26.1"
app = marimo.App(width="full")


@app.cell
def _():
    import torch
    import marimo as mo

    return mo, torch


@app.cell
def _(torch):
    print(torch.__version__)


@app.cell
def _(torch):
    # scarlar
    x = torch.tensor(5.0)
    x
    return (x,)


@app.cell
def _(x):
    # inspect the scalar using ndim
    x.ndim


@app.cell
def _(torch):
    # 1D feature vecotr
    features = torch.tensor([1.0, 3.0, 2.0, 10.0])
    features
    return (features,)


@app.cell
def _(features):
    # inspect the vecotors shape
    features.shape # 4 means we have 4 elements along one axis


@app.cell
def _(torch):
    # 2D (batch table rows)
    batch = torch.tensor([
        [1.5, 3.0, 2.0, 10.0],
        [2.0, 4.0, 3.0, 5.0],
        [1.0, 2.0, 1.0, 20.0],
    ])
    batch


@app.cell
def _(torch):
    # 3D RGB image tensor
    image = torch.rand(3, 224, 224) # we use rand to fill the  

    # channel, height, widht
    image.shape


@app.cell
def _(torch):
    # create 4D batch of images
    batch_images = torch.rand(32, 3, 224, 224) # 32 images in 1 batch with the format called NCHW
    batch_images.shape


@app.cell
def _(torch):
    # so a video would need a sequence of image frames to its 5D
    # create a 5D video batch tensor
    video_batch = torch.rand(8, 3, 16, 224, 224)
    video_batch.shape


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # built in functions for creating tensors
    """)


@app.cell
def _(torch):
    # Create zeros tensor - great for initializing placeholder arrays
    zeros = torch.zeros(3, 4)
    zeros


@app.cell
def _(torch):
    # Create ones tensor - great at creating masks, they are also useful in initializing bias values in NN models
    ones = torch.ones(2, 3)
    ones


@app.cell
def _(torch):
    # rand fills tensor with random numbers, with values between 0 and 1, drawn from a uniform distribution. they are essential or initializing NN weights before training begins
    random = torch.rand(3, 3)
    random


@app.cell
def _(torch):
    # an empty tensor allocates memory without initializing it so it does not fill it with values, only advantage is speed, so you can use it over zeros if you would override all values
    empty = torch.empty(2, 2)
    empty


@app.cell
def _(torch):
    # build a 1D tensor from a list
    a = torch.tensor([10, 20, 30])
    a


@app.cell
def _(torch):
    # build a 2D tensor from nested lists - must all have the same length
    m = torch.tensor([
        [1, 2, 3],
        [4, 5 ,6]
    ])
    m


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # useful tensor metadata
    """)


@app.cell
def _(torch):
    # create sample tensor
    t = torch.rand(2, 3)
    print("shape: ", t.shape) # attribute
    print("size: ", t.size()) # method

    # you can see above the att and method both return torch.Size but size() just has an optional arg. look up Uniform Access Principle via @property decorators.
    return (t,)


@app.cell
def _(t):
    # inspect ndim and numel
    print("ndim: ", t.ndim) # number of dimensions
    print("numel: ", t.numel()) # total number of elements, simpially the product of all dimension sizes i.e. 2 x 3


@app.cell
def _(t):
    # dtype, device, requires_grad - these tell us about data type, location and gradient tracking
    print("dtype: ", t.dtype) # determines how much memory the tensor uses, effects memory usage, precision and speed, float 32 is by default which is 32 bits or 4 bytes per number which is the standard for deep learning
    print("device: ", t.device) # determines where computations happen
    print("requires_grad: ", t.requires_grad) # whether a tensor participates in AAD during training


@app.cell
def _(torch):
    # compare float32 and float64
    f32 = torch.tensor([1.0, 2.0, 3.0], dtype=torch.float32)
    f64 = torch.tensor([1.0, 2.0, 3.0], dtype=torch.float64)
    print("f32: ", f32.dtype)
    print("f64: ", f64.dtype)

    # compare float16 and bfloat16 - used for ultra fast GPU and larger batch sizes
    f16 = torch.tensor([1.0, 2.0], dtype=torch.float16)
    bf16 = torch.tensor([1.0, 2.0], dtype=torch.bfloat16)
    print("f16: ", f16.dtype) # uses only 2 bytes per number, found in computer vision
    print("bf16: ", bf16.dtype) # also 2 bytes but wider range, found in LLMs


@app.cell
def _(torch):
    # examine in64 / long
    labels = torch.tensor([0, 1, 2, 3])
    print("labels dtype: ", labels.dtype)


@app.cell
def _(torch):
    # examine boolean tensors
    mask = torch.tensor([True, False, True]) # only 1 byte, you can use them to select or hide specific elements in a tensor
    print("mask dtype: ", mask.dtype)


@app.cell
def _(torch):
    # convert between dtypes
    float_tensor = torch.tensor([1.5, 2.5, 3.5])
    int_tensor = float_tensor.to(torch.int64) # use when model expects a specific dtype to avoid silent errors during training
    print("original: ", float_tensor.dtype)
    print("converted: ", int_tensor.dtype, int_tensor) # decimals get truncated not rounded i.e 1.5 becomes 1


@app.cell
def _():
    # labels are categories which are whole numbers - the cross entrophy loss function expects long labels specifically, if you pass float labels you will get an error
    # features and weights are continous measurements so they need decimal precision
    return


@app.cell
def _(torch):
    # features vs labels dtypes - common in classification tasks
    features_1 = torch.tensor([1.5, 3.0, 2.0], dtype=torch.float32)
    labels_1 = torch.tensor([0, 1, 2], dtype=torch.long)

    print("features dtype: ", features_1.dtype)
    print("labels dtype: ", labels_1.dtype)


@app.cell
def _(torch):
    # checkpoint solutions

    # one greyscale image: 1 channel, 28 x 28 pixels
    greyscale = torch.rand(1, 28, 28)

    # Batch of 16 RGB images: 16 images, 3 channels. 64x64 pixels
    rgb_batch = torch.rand(16, 3, 64, 64)

    # Batch of 16 class labels
    label_batch = torch.tensor(
        [0,1,2,3,4,5,6,7,8,9,0,1,2,3,4,5],
        dtype=torch.long
    )

    ###### print metadata for each
    for name, tensor in [
        ("greyscale", greyscale),
        ("rgb_batch", rgb_batch),
        ("labels", label_batch),
    ]:
        print(f"{name}")
        print(f"{tensor.shape}")
        print(f"{tensor.ndim}")
        print(f"{tensor.numel()}")
        print(f"{tensor.dtype}")
        print() # just to add spacing in the print console


if __name__ == "__main__":
    app.run()
