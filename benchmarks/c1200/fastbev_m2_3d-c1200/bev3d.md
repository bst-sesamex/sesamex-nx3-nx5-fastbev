# Fast-BEV · `fastbev_m2_3d-c1200`

Multi-camera 3D detection · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `fastbev_m2` · part 2 of 2 (`3d`)

Parts in execution order: [`fastbev_m2_2d-c1200`](../../../benchmarks/c1200/fastbev_m2_2d-c1200/bev3d.md) → **`fastbev_m2_3d-c1200`**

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
| Latency (median) | **12.562 ms** (rounds: 12.563, 12.561, 12.562 ms, 50 inferences per round) |
| Equivalent rate | **79.60 FPS** |
| Probe latency | 12.599 ms |
| NPU memory | 61.9 MiB (weights 7.1 MiB, internal 14.0 MiB, I/O 40.7 MiB) |
| Stability | 281 inferences in 5.02 s, 0 failures |
| `fastbev_m2` (each package once) | **19.622 ms / 50.96 FPS** |
| Model UID | `0xa07b6ac7` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input.1` | 1x1024x200x200 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/fastbev_m2_3d-c1200/`, compiled from [`conversion/configs/c1200/fastbev_m2_3d-c1200/bev3d.yaml`](../../../conversion/configs/c1200/fastbev_m2_3d-c1200/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `fastbev_m2_3d.ModelGraph.bin` | 56 | `bfad4020b9e4489129fac7775a1e6af2d8dad6419671103a7db2712247825c08` |
| `fastbev_m2_3d.ModelGraph.bin.txt` | 770 | `f9f55ecc3dc81ac44e66051fa8c3a246cb6d36961e4ed7f5a3b3e3d8443b4bd5` |
| `fastbev_m2_3d.meta` | 4,366 | `f7c6d9a9218b86f1a857781c0a26a0875c5bd0fd6e5eafc3038f18695ef04611` |
| `fastbev_m2_3d.sdag.bin` | 48,384 | `40b864281af4ab40c4ba044f9739fedeecda82e07bd92b28cf1969911dab7388` |
| `weights.bin` | 7,447,104 | `125db3c074b0b7b24ab55cee1c8e02200138131c1fb42b1c9dc735f2345c86c1` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 fastbev_m2
sh tools/benchmark.sh fastbev_m2 --chip c1200
```
