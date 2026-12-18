# Fast-BEV · `fastbev_m2_2d-a1000`

Multi-camera 3D detection · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `fastbev_m2` · part 1 of 2 (`2d`)

Parts in execution order: **`fastbev_m2_2d-a1000`** → [`fastbev_m2_3d-a1000`](../../../benchmarks/a1000/fastbev_m2_3d-a1000/bev3d.md)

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
| Latency (median) | **13.895 ms** (rounds: 13.884, 13.895, 13.898 ms, 50 inferences per round) |
| Equivalent rate | **71.97 FPS** |
| Probe latency | 13.828 ms |
| NPU memory | 45.4 MiB (weights 20.8 MiB, internal 21.2 MiB, I/O 3.4 MiB) |
| Stability | 340 inferences in 5.01 s, 0 failures |
| `fastbev_m2` (each package once) | **41.018 ms / 24.38 FPS** |
| Model UID | `0xc8b3ed63` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input.1` | 1x3x256x704 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/fastbev_m2_2d-a1000/`, compiled from [`conversion/configs/a1000/fastbev_m2_2d-a1000/bev3d.yaml`](../../../conversion/configs/a1000/fastbev_m2_2d-a1000/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `fastbev_m2_2d.ModelGraph.bin` | 372 | `84779fb212ebc11343c7d849f6167075550e6b365f70513e72a358e4e207b230` |
| `fastbev_m2_2d.ModelGraph.bin.txt` | 6,347 | `c68519c23d93dd1f08706979618918bb0172ab606f7464b4439e72e73732631a` |
| `fastbev_m2_2d.meta` | 2,576 | `a5b094215416b7769546a5f78c336fdb83a9b05e66fd7114163284adebece8a3` |
| `fastbev_m2_2d.sdag.bin` | 38,912 | `a710bee2a3a8daa8c6f081c7ed911fdbe7006df0ce481b17430910c5f28d290a` |
| `weights.bin` | 21,766,656 | `cc0862495fd12344b87b3a016166f693a2f4f842b8ca51b897b0171234da5421` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 fastbev_m2
sh tools/benchmark.sh fastbev_m2 --chip a1000
```
