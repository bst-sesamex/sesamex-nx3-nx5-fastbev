# Fast-BEV · `fastbev_m5_2d-a1000`

Multi-camera 3D detection · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `fastbev_m5` · part 1 of 2 (`2d`)

Parts in execution order: **`fastbev_m5_2d-a1000`** → [`fastbev_m5_3d-a1000`](../../../benchmarks/a1000/fastbev_m5_3d-a1000/bev3d.md)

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
| Latency (median) | **59.518 ms** (rounds: 59.525, 59.517, 59.518 ms, 20 inferences per round) |
| Equivalent rate | **16.80 FPS** |
| Probe latency | 59.444 ms |
| NPU memory | 259.9 MiB (weights 23.3 MiB, internal 222.8 MiB, I/O 13.8 MiB) |
| Stability | 80 inferences in 5.06 s, 0 failures |
| `fastbev_m5` (each package once) | **136.024 ms / 7.35 FPS** |
| Model UID | `0x962ee9f3` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input.1` | 1x3x512x1408 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/fastbev_m5_2d-a1000/`, compiled from [`conversion/configs/a1000/fastbev_m5_2d-a1000/bev3d.yaml`](../../../conversion/configs/a1000/fastbev_m5_2d-a1000/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `fastbev_m5_2d.ModelGraph.bin` | 372 | `cd0ed77a8f92c517bc76c08c453529302f51236e09d4359d3726cfd1ab7f45b2` |
| `fastbev_m5_2d.ModelGraph.bin.txt` | 6,363 | `23a149dd48183c7ddc5edfca6535c2ecd3dc0a96492b51d1d437678e4d04cabd` |
| `fastbev_m5_2d.meta` | 2,586 | `aefa332c6255a5e22f7f975805ecc597e822d3f9b8fc331261770294927ecda1` |
| `fastbev_m5_2d.sdag.bin` | 35,328 | `e72ee61beea77db1eb2ec9469de263c5aa6e617ab893808c69126010a98ffba6` |
| `weights.bin` | 24,441,344 | `e683d007ab56d5d5a7b505adfa3ba61304dc386b868696c15844573031fca24e` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 fastbev_m5
sh tools/benchmark.sh fastbev_m5 --chip a1000
```
