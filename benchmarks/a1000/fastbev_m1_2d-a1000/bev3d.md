# Fast-BEV · `fastbev_m1_2d-a1000`

Multi-camera 3D detection · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `fastbev_m1` · part 1 of 2 (`2d`)

Parts in execution order: **`fastbev_m1_2d-a1000`** → [`fastbev_m1_3d-a1000`](../../../benchmarks/a1000/fastbev_m1_3d-a1000/bev3d.md)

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
| Latency (median) | **15.324 ms** (rounds: 15.316, 15.336, 15.324 ms, 20 inferences per round) |
| Equivalent rate | **65.26 FPS** |
| Probe latency | 15.298 ms |
| NPU memory | 39.3 MiB (weights 11.1 MiB, internal 22.8 MiB, I/O 5.4 MiB) |
| Stability | 300 inferences in 5.02 s, 0 failures |
| `fastbev_m1` (each package once) | **35.177 ms / 28.43 FPS** |
| Model UID | `0xcd27af83` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input.1` | 1x3x320x880 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/fastbev_m1_2d-a1000/`, compiled from [`conversion/configs/a1000/fastbev_m1_2d-a1000/bev3d.yaml`](../../../conversion/configs/a1000/fastbev_m1_2d-a1000/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `fastbev_m1_2d.ModelGraph.bin` | 252 | `d0318e2057b929f036636dbb027c3812a0141f2fb28f2ad795aad309a43e8691` |
| `fastbev_m1_2d.ModelGraph.bin.txt` | 4,215 | `5a53625c3e0cd45267bf06573258a41ed5c3f44f2a80ddc854fbd3881b5b107e` |
| `fastbev_m1_2d.meta` | 2,651 | `ddcf34c0b6f5fe332970d5cbce1095ee0aa31d69c3421600e166be1e35ce63e9` |
| `fastbev_m1_2d.sdag.bin` | 28,928 | `ad3704b24f8f216dbbc08d9f391fb7f9993ed96b9965a6bd36759b9ff16ea7f4` |
| `weights.bin` | 11,606,528 | `916f278818bb4661d2785ba8d27a61e7dddd94a74f264249682ad15dd694b7d5` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 fastbev_m1
sh tools/benchmark.sh fastbev_m1 --chip a1000
```
