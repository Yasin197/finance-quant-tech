import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    - uniform vs random value tensors, making every random experiment reproducable
    - deterministic ranges, identity matrices, and controlled random seeds
    - exact structural differences between step-based `torch.arange` and count-based `torch.linspace`
    - harness constant fillers with `torch.full` and `torch.eye`, and automatically duplicate shape metadata using PyTorch like-functions (`zeros_like`, `ones_like`)
    - index shuffling with `torch.randperm`
    """)


@app.cell
def _():
    import torch

    return (torch,)


@app.cell
def _(torch):
    print(torch.__version__)


@app.cell
def _(torch):
    # arange - a tensor from a starting number up to but not including the end number - it will infer the dtype based on what you supply it - arange is step based when step size matters
    t_range = torch.arange(start=0, end=10, step=1)
    print(t_range)


@app.cell
def _(torch):
    # linspace - count space, use it when the number of number of points matters
    t_lin = torch.linspace(start=0.0, end=1.0, steps=5)
    t_lin


@app.cell
def _(torch):
    # torch.full - creates a tensor with constant value, its useful when initialzing weight matrices, mask fixtures or tests with known baseline
    t_full = torch.full(size=(3, 3), fill_value=7.0)
    t_full
    return (t_full,)


@app.cell
def _(torch):
    # torch.eye is short for the identity matrix which 0s and 1s on the diagonal
    t_eye = torch.eye(n=4)
    t_eye


@app.cell
def _(t_full, torch):
    # like functions - auto create same shape tensors as in prod, ML models need to create masks. they eliminate a whole class of silent deployment bugs when inputs, precision, hardware, or memory layouts change at runtime
    t_zeros_like = torch.zeros_like(t_full)
    t_ones_like = torch.ones_like(t_full)
    print(t_zeros_like)
    print()
    print(t_ones_like)


@app.cell
def _(torch):
    # uniform vs randomly distributed tensors
    # uniform = each value is eaqually likely between 0 and 1
    # normal distribtion = value cluster around a mean of 0 and SD of 1

    t_rand = torch.rand(size=(2, 4))
    t_randn = torch.randn(size=(2, 4))
    print(t_rand)
    print()
    print(t_randn)

    # these are used in weight initialization strategies like Xavier and Kaiming

    # use rand when you need numbers to be positive and bounded e.g. drop-out masks or probability scores

    # use randn when you may need negative numbers symetrically around 0 e.g. weight matrcies in linear layers of noise augmentation


@app.cell
def _(torch):
    # Random permutation - randperm - returns a 1D tensor containing every integer from 0 to n - 1 once, in a random order.  acts as PyTorch's index-shuffling primitive for splitting/shuffling a dataset for training for examples
    t_perm = torch.randperm(n=8)
    t_perm


@app.cell
def _(torch):
    # detect the available device
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(device)
    return (device,)


@app.cell
def _(device, torch):
    # dtype and device creation
    t_f16 = torch.arange(
        start=0,
        end=6,
        step=1,
        dtype=torch.float16,
        device=device
    )

    print(t_f16.dtype)
    print(t_f16.device)


@app.cell
def _(torch):
    # same seed - reproducable - controls pytorch prng state, does not garuentee full cross hardware reproducability. you shoudl store the seed as a constant at the top of your file.
    torch.manual_seed(42)
    c = torch.rand(3)

    torch.manual_seed(42)
    d = torch.rand(3)
    print(c, d)
    print("c equals d: ", torch.equal(c, d))

    torch.manual_seed(99)
    e = torch.rand(3)
    print("c equals e: ", torch.equal(c, e))


if __name__ == "__main__":
    app.run()
