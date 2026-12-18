# Fast-BEV · `fastbev_m5_3d-a1000`

Multi-camera 3D detection · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `fastbev_m5` · part 2 of 2 (`3d`)

Parts in execution order: [`fastbev_m5_2d-a1000`](../../../benchmarks/a1000/fastbev_m5_2d-a1000/bev3d.md) → **`fastbev_m5_3d-a1000`**

## Test environment

| Item | Value |
|---|---|
| Board | Kalos · NX-3 (A1000) |
| System | BST OS `2.1.0_20261117-001338_371859`, kernel `5.10.59+2.0.0-rt52` |
| Runtime | libbsnnrt `0.13.0`, bstnpu `0.1.5`, firmware `master-v8.0.0`, auto engine |
| Tool | `tools/bench/bsnn_bench` (native C++17 build) |
| Method | Random input, batch 1. One untimed warm-up. Each of three rounds averages N synchronous `bsnn_run` + `bsnn_wait` calls. Report the median of the round means. Exclude input copies, explicit memory synchronization, CPU preprocessing and postprocessing. |
| Round length | A separate probe selects 50, 20, 8 or 3 calls per round at thresholds of 15, 80 and 300 ms. |
| Stability | Separate back-to-back run for at least 5 seconds after timing. |
| Date | 2026-12-18 |

## Results

| Item | Value |
|---|---|
| Timing status | Completed |
| Latency (median) | **76.506 ms** (rounds: 76.506, 76.510, 76.493 ms, 20 inferences per round) |
| Equivalent rate | **13.07 FPS** |
| Probe latency | 76.431 ms |
| NPU memory | 207.7 MiB (weights 14.2 MiB, internal 99.4 MiB, I/O 94.2 MiB) |
| Stability | 48 inferences in 5.10 s, 0 failures |
| `fastbev_m5` (each package once) | **136.024 ms / 7.35 FPS** |
| Model UID | `0x49ab370e` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input.1` | 1x1536x250x250 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/fastbev_m5_3d-a1000/`, compiled from [`conversion/configs/a1000/fastbev_m5_3d-a1000/bev3d.yaml`](../../../conversion/configs/a1000/fastbev_m5_3d-a1000/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `fastbev_m5_3d.ModelGraph.bin` | 56 | `bfad4020b9e4489129fac7775a1e6af2d8dad6419671103a7db2712247825c08` |
| `fastbev_m5_3d.ModelGraph.bin.txt` | 770 | `f9f55ecc3dc81ac44e66051fa8c3a246cb6d36961e4ed7f5a3b3e3d8443b4bd5` |
| `fastbev_m5_3d.meta` | 4,300 | `c33c4d8bc369e747e81911f7273bdaa6181f9aebf3d66968d7f2b8480fdf3071` |
| `fastbev_m5_3d.sdag.bin` | 56,320 | `e42020ae4b6600718e774dd8342a1a393798199a0b13ac66a78ff32aa3ccbe3f` |
| `weights.bin` | 14,840,128 | `4e8156dbb5af9b6884830a6421b7c769bc99ebe0118cfb3019cfd7160a85343b` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 fastbev_m5
sh tools/benchmark.sh fastbev_m5 --chip a1000
```
