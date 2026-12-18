# Fast-BEV · `fastbev_m5_2d-c1200`

Multi-camera 3D detection · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `fastbev_m5` · part 1 of 2 (`2d`)

Parts in execution order: **`fastbev_m5_2d-c1200`** → [`fastbev_m5_3d-c1200`](../../../benchmarks/c1200/fastbev_m5_3d-c1200/bev3d.md)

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
| Latency (median) | **34.381 ms** (rounds: 34.381, 34.368, 34.388 ms, 20 inferences per round) |
| Equivalent rate | **29.09 FPS** |
| Probe latency | 34.392 ms |
| NPU memory | 259.9 MiB (weights 23.3 MiB, internal 222.8 MiB, I/O 13.8 MiB) |
| Stability | 139 inferences in 5.00 s, 0 failures |
| `fastbev_m5` (each package once) | **70.189 ms / 14.25 FPS** |
| Model UID | `0xef407974` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input.1` | 1x3x512x1408 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/fastbev_m5_2d-c1200/`, compiled from [`conversion/configs/c1200/fastbev_m5_2d-c1200/bev3d.yaml`](../../../conversion/configs/c1200/fastbev_m5_2d-c1200/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `fastbev_m5_2d.ModelGraph.bin` | 372 | `cd0ed77a8f92c517bc76c08c453529302f51236e09d4359d3726cfd1ab7f45b2` |
| `fastbev_m5_2d.ModelGraph.bin.txt` | 6,363 | `23a149dd48183c7ddc5edfca6535c2ecd3dc0a96492b51d1d437678e4d04cabd` |
| `fastbev_m5_2d.meta` | 2,584 | `182915c05626928558ea93a7e33766f4418fa8165415ef9ae55cd39a24be5715` |
| `fastbev_m5_2d.sdag.bin` | 35,328 | `29b617439670f2c63884e4797276a0bdbb0a5550282e7123b1e4619a20d1753d` |
| `weights.bin` | 24,441,344 | `499b633cfced6dec81d3931847854270f847948cbca65bcc25e609534ed2f396` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 fastbev_m5
sh tools/benchmark.sh fastbev_m5 --chip c1200
```
