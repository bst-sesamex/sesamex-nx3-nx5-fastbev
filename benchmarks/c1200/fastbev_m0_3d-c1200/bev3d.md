# Fast-BEV · `fastbev_m0_3d-c1200`

Multi-camera 3D detection · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `fastbev_m0` · part 2 of 2 (`3d`)

Parts in execution order: [`fastbev_m0_2d-c1200`](../../../benchmarks/c1200/fastbev_m0_2d-c1200/bev3d.md) → **`fastbev_m0_3d-c1200`**

## Test environment

| Item | Value |
|---|---|
| Board | Aura · NX-5 (C1200) |
| System | BST OS `V2.1.1_20261210-224245_391612`, kernel `6.1.64-rt17` |
| Runtime | libbsnnrt `0.13.0`, bstnpu `0.2.3`, firmware `master-v8.0.0`, auto engine |
| Tool | `tools/bench/bsnn_bench` (native C++17 build) |
| Method | Random input, batch 1. One untimed warm-up. Each of three rounds averages N synchronous `bsnn_run` + `bsnn_wait` calls. Report the median of the round means. Exclude input copies, explicit memory synchronization, CPU preprocessing and postprocessing. |
| Round length | A separate probe selects 50, 20, 8 or 3 calls per round at thresholds of 15, 80 and 300 ms. |
| Stability | Separate back-to-back run for at least 5 seconds after timing. |
| Date | 2026-12-18 |

## Results

| Item | Value |
|---|---|
| Timing status | Completed |
| Latency (median) | **8.902 ms** (rounds: 8.902, 8.902, 8.907 ms, 50 inferences per round) |
| Equivalent rate | **112.33 FPS** |
| Probe latency | 8.880 ms |
| NPU memory | 52.8 MiB (weights 3.7 MiB, internal 8.4 MiB, I/O 40.7 MiB) |
| Stability | 353 inferences in 5.01 s, 0 failures |
| `fastbev_m0` (each package once) | **13.488 ms / 74.14 FPS** |
| Model UID | `0xdc48a09f` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input.1` | 1x1024x200x200 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/fastbev_m0_3d-c1200/`, compiled from [`conversion/configs/c1200/fastbev_m0_3d-c1200/bev3d.yaml`](../../../conversion/configs/c1200/fastbev_m0_3d-c1200/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `fastbev_m0_3d.ModelGraph.bin` | 56 | `bfad4020b9e4489129fac7775a1e6af2d8dad6419671103a7db2712247825c08` |
| `fastbev_m0_3d.ModelGraph.bin.txt` | 770 | `f9f55ecc3dc81ac44e66051fa8c3a246cb6d36961e4ed7f5a3b3e3d8443b4bd5` |
| `fastbev_m0_3d.meta` | 4,382 | `d403feeb9df7bf1ab45e8179f1e1f8fbbfce9651c33614878271c0b5c4a90ece` |
| `fastbev_m0_3d.sdag.bin` | 41,216 | `9a1f5c203f039905a346457a4037fd9fa20a5c7bbc0676e1d84833376808a78c` |
| `weights.bin` | 3,926,848 | `42d821840b8d100186d647a8e59f02fa45156d4c6b31a1c9861983aae1b05b34` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 fastbev_m0
sh tools/benchmark.sh fastbev_m0 --chip c1200
```
