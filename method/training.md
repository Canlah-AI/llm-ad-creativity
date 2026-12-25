# How the layers were retrained

| | Qwen3-8B | GLM-4-9B-0414 |
|---|---|---|
| Weights | [mlx-community/Qwen3-8B-4bit](https://huggingface.co/mlx-community/Qwen3-8B-4bit) | [mlx-community/GLM-4-9B-0414-4bit](https://huggingface.co/mlx-community/GLM-4-9B-0414-4bit) |
| Layers in all | 36 | 40 |
| `last4`, counted from 1 | 33–36 | 37–40 |
| `middle4`, counted from 1 | 17–20 | 19–22 |
| Weights trained, `last4` and `middle4` alike | 655,360 | 557,056 |
| Weights trained, `all_layers` | 5,898,240 | 5,570,560 |

Only the key and value projections of the attention are trained, through LoRA ([Hu et al.](https://arxiv.org/abs/2106.09685)): rank 16, scale 20. Adam at 1e-4, gradients clipped at 1.0, 100 steps of 4 lessons, loss on the answer only. Three trainings per version, each with its own random start and lesson order. Everything ran on one M1 Max with 64 GB, with [mlx-lm](https://github.com/ml-explore/mlx-lm).

The learning comparison (`data/heldout_loss.csv`) is the loss on the 30 held-out lessons before and after training. One training of `last4` and one of `middle4` start from the same model, see the same lessons, take the same number of steps and move the same number of weights; only the depth differs.

The first study used the same recipe on Qwen3-8B with other depths: the last layer alone (rank 16 and rank 128), the last 4, the last 8, one middle layer, all 36. One training each.

The functions that did it, as they ran (`G` is `mlx_lm.generate`; `BATCH`, `ITERS`, `LR` are 4, 100 and 1e-4):

```python
def build_examples(tok, rows: list[dict]) -> list[tuple[list[int], int]]:
    out = []
    for r in rows:
        p = chat_prompt(tok, r["prompt"])
        pid = tok.encode(p)
        full = tok.encode(p + r["answer"] + "<|im_end|>")
        n_prompt = len(pid) if full[:len(pid)] == pid else max(1, len(full) - len(tok.encode(r["answer"])) - 1)
        out.append((full, n_prompt))
    return out


def batch_arrays(batch, pad: int):
    L = max(len(f) for f, _ in batch)
    arr = mx.array([f + [pad] * (L - len(f)) for f, _ in batch])
    inp, tgt = arr[:, :-1], arr[:, 1:]
    pos = mx.arange(L - 1)[None, :]
    lens = mx.array([len(f) for f, _ in batch])[:, None]
    npr = mx.array([p for _, p in batch])[:, None]
    mask = (pos >= npr - 1) & (pos < lens - 1)          # only the answer tokens count
    return inp, tgt, mask


def loss_fn(model, inp, tgt, mask):
    ce = nn.losses.cross_entropy(model(inp), tgt, reduction="none")
    m = mask.astype(ce.dtype)
    return (ce * m).sum() / m.sum()


def add_kv_lora(model, layers: list[int], rank: int) -> int:
    model.freeze()
    for i in layers:
        attn = model.layers[i].self_attn
        attn.k_proj = LoRALinear.from_base(attn.k_proj, r=rank, scale=20.0)
        attn.v_proj = LoRALinear.from_base(attn.v_proj, r=rank, scale=20.0)
    return sum(v.size for _, v in tree_flatten(model.trainable_parameters()))


def train(model, examples, pad: int, seed: int) -> list[float]:
    opt = optim.Adam(learning_rate=LR)
    step = nn.value_and_grad(model, loss_fn)
    rng = random.Random(seed)
    order: list[int] = []
    curve = []
    model.train()
    for it in range(ITERS):
        if len(order) < BATCH:
            order = list(range(len(examples)))
            rng.shuffle(order)
        inp, tgt, mask = batch_arrays([examples[order.pop()] for _ in range(BATCH)], pad)
        loss, grads = step(model, inp, tgt, mask)
        grads, _ = optim.clip_grad_norm(grads, max_norm=1.0)
        opt.update(model, grads)
        mx.eval(model.parameters(), opt.state, loss)
        curve.append(round(loss.item(), 4))
        if (it + 1) % 50 == 0 or SMOKE and (it + 1) % 5 == 0:
            say(f"    step {it + 1}/{ITERS} loss {sum(curve[-10:]) / len(curve[-10:]):.3f}")
    model.eval()
    return curve
```
