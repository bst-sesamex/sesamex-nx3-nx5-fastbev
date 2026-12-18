# Fast-BEV · `fastbev_m4_2d-a1000`

Multi-camera 3D detection · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `fastbev_m4` · part 1 of 2 (`2d`)

Parts in execution order: **`fastbev_m4_2d-a1000`** → [`fastbev_m4_3d-a1000`](../../../benchmarks/a1000/fastbev_m4_3d-a1000/bev3d.md)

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
| Latency (median) | **25.882 ms** (rounds: 25.869, 25.887, 25.882 ms, 20 inferences per round) |
| Equivalent rate | **38.64 FPS** |
| Probe latency | 25.850 ms |
| NPU memory | 115.8 MiB (weights 23.3 MiB, internal 87.1 MiB, I/O 5.4 MiB) |
| Stability | 184 inferences in 5.02 s, 0 failures |
| `fastbev_m4` (each package once) | **102.385 ms / 9.77 FPS** |
| Model UID | `0xe35cd94f` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input.1` | 1x3x320x880 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/fastbev_m4_2d-a1000/`, compiled from [`conversion/configs/a1000/fastbev_m4_2d-a1000/bev3d.yaml`](../../../conversion/configs/a1000/fastbev_m4_2d-a1000/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `fastbev_m4_2d.ModelGraph.bin` | 364 | `d0abf994adc1ab11d977453d189638d65fedafb5ae706cf7b40318f0e506bbb0` |
| `fastbev_m4_2d.ModelGraph.bin.txt` | 6,213 | `9e088cbeb46fa5f74142b0112433a410e7dc811ca2f3bc2f21922f55bfbb6c56` |
| `fastbev_m4_2d.meta` | 2,540 | `fa29e217a6d67c9ba2d52db9fd7bbae70704d4aa57add20d3b217c000e15e2fb` |
| `fastbev_m4_2d.sdag.bin` | 35,072 | `f64fbc1b10daa0470014ce66b86679fdceda938ef728a5e66547d5d212b9d65e` |
| `weights.bin` | 24,441,344 | `8f3811311d674ab47c2efd2bd56f9be4604d387f07c2c5586cded349381433bf` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 fastbev_m4
sh tools/benchmark.sh fastbev_m4 --chip a1000
```
