# Fast-BEV · `fastbev_m1_2d-c1200`

Multi-camera 3D detection · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `fastbev_m1` · part 1 of 2 (`2d`)

Parts in execution order: **`fastbev_m1_2d-c1200`** → [`fastbev_m1_3d-c1200`](../../../benchmarks/c1200/fastbev_m1_3d-c1200/bev3d.md)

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
| Latency (median) | **7.239 ms** (rounds: 7.251, 7.239, 7.228 ms, 50 inferences per round) |
| Equivalent rate | **138.14 FPS** |
| Probe latency | 7.295 ms |
| NPU memory | 39.3 MiB (weights 11.1 MiB, internal 22.8 MiB, I/O 5.4 MiB) |
| Stability | 632 inferences in 5.01 s, 0 failures |
| `fastbev_m1` (each package once) | **16.148 ms / 61.93 FPS** |
| Model UID | `0xa68e9926` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input.1` | 1x3x320x880 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/fastbev_m1_2d-c1200/`, compiled from [`conversion/configs/c1200/fastbev_m1_2d-c1200/bev3d.yaml`](../../../conversion/configs/c1200/fastbev_m1_2d-c1200/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `fastbev_m1_2d.ModelGraph.bin` | 252 | `d0318e2057b929f036636dbb027c3812a0141f2fb28f2ad795aad309a43e8691` |
| `fastbev_m1_2d.ModelGraph.bin.txt` | 4,215 | `5a53625c3e0cd45267bf06573258a41ed5c3f44f2a80ddc854fbd3881b5b107e` |
| `fastbev_m1_2d.meta` | 2,648 | `531cdd8eded8b8438671b743989788d343f462f1e7d32c4f5954838a2c1bef14` |
| `fastbev_m1_2d.sdag.bin` | 22,528 | `9e3d474bf0b2efd72fce0f20ef55acc796fe2f76343ccb81717baaf5ff5b73d0` |
| `weights.bin` | 11,606,528 | `77fc1d3f36e916ad19927ab4e110aa820a8239711ed7b025851fde6631c573d3` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 fastbev_m1
sh tools/benchmark.sh fastbev_m1 --chip c1200
```
