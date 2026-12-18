# Fast-BEV · `fastbev_m4_2d-c1200`

Multi-camera 3D detection · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `fastbev_m4` · part 1 of 2 (`2d`)

Parts in execution order: **`fastbev_m4_2d-c1200`** → [`fastbev_m4_3d-c1200`](../../../benchmarks/c1200/fastbev_m4_3d-c1200/bev3d.md)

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
| Latency (median) | **15.392 ms** (rounds: 15.425, 15.382, 15.392 ms, 20 inferences per round) |
| Equivalent rate | **64.97 FPS** |
| Probe latency | 15.464 ms |
| NPU memory | 115.8 MiB (weights 23.3 MiB, internal 87.1 MiB, I/O 5.4 MiB) |
| Stability | 312 inferences in 5.01 s, 0 failures |
| `fastbev_m4` (each package once) | **51.197 ms / 19.53 FPS** |
| Model UID | `0xd7ca4a60` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input.1` | 1x3x320x880 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/fastbev_m4_2d-c1200/`, compiled from [`conversion/configs/c1200/fastbev_m4_2d-c1200/bev3d.yaml`](../../../conversion/configs/c1200/fastbev_m4_2d-c1200/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `fastbev_m4_2d.ModelGraph.bin` | 364 | `d0abf994adc1ab11d977453d189638d65fedafb5ae706cf7b40318f0e506bbb0` |
| `fastbev_m4_2d.ModelGraph.bin.txt` | 6,213 | `9e088cbeb46fa5f74142b0112433a410e7dc811ca2f3bc2f21922f55bfbb6c56` |
| `fastbev_m4_2d.meta` | 2,538 | `f017b060d705596110ee4faa52d794d36cf8656bf968576aa088a177e71bcdb3` |
| `fastbev_m4_2d.sdag.bin` | 35,072 | `7a9f3da460aca6f25fcb0004836c267a5c4677f0f48134341377aba2dd0e54cc` |
| `weights.bin` | 24,441,344 | `6242d88232bb686228064c941af092570e7f67ab556d3fbaeec415c3e48e69e1` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 fastbev_m4
sh tools/benchmark.sh fastbev_m4 --chip c1200
```
