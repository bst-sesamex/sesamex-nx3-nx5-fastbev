# Fast-BEV · `fastbev_m2_3d-a1000`

Multi-camera 3D detection · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `fastbev_m2` · part 2 of 2 (`3d`)

Parts in execution order: [`fastbev_m2_2d-a1000`](../../../benchmarks/a1000/fastbev_m2_2d-a1000/bev3d.md) → **`fastbev_m2_3d-a1000`**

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
| Latency (median) | **27.123 ms** (rounds: 27.112, 27.123, 27.130 ms, 20 inferences per round) |
| Equivalent rate | **36.87 FPS** |
| Probe latency | 27.055 ms |
| NPU memory | 61.2 MiB (weights 7.1 MiB, internal 13.3 MiB, I/O 40.7 MiB) |
| Stability | 126 inferences in 5.02 s, 0 failures |
| `fastbev_m2` (each package once) | **41.018 ms / 24.38 FPS** |
| Model UID | `0x620e64d2` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input.1` | 1x1024x200x200 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/fastbev_m2_3d-a1000/`, compiled from [`conversion/configs/a1000/fastbev_m2_3d-a1000/bev3d.yaml`](../../../conversion/configs/a1000/fastbev_m2_3d-a1000/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `fastbev_m2_3d.ModelGraph.bin` | 56 | `bfad4020b9e4489129fac7775a1e6af2d8dad6419671103a7db2712247825c08` |
| `fastbev_m2_3d.ModelGraph.bin.txt` | 770 | `f9f55ecc3dc81ac44e66051fa8c3a246cb6d36961e4ed7f5a3b3e3d8443b4bd5` |
| `fastbev_m2_3d.meta` | 4,368 | `fa0a123176016368479299d6e86eda90e70b1e031c8d647bba10cab0ebd3f3f4` |
| `fastbev_m2_3d.sdag.bin` | 48,640 | `4698e909700352af45d207f8811928d4ab8b39849b685dfe87cb22505f526f10` |
| `weights.bin` | 7,447,104 | `a543a582f9d461fba1b5364c974cb167b2c7b99ce405509b9046fb03064dba07` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 fastbev_m2
sh tools/benchmark.sh fastbev_m2 --chip a1000
```
