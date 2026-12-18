# Fast-BEV · `fastbev_m1_3d-a1000`

Multi-camera 3D detection · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `fastbev_m1` · part 2 of 2 (`3d`)

Parts in execution order: [`fastbev_m1_2d-a1000`](../../../benchmarks/a1000/fastbev_m1_2d-a1000/bev3d.md) → **`fastbev_m1_3d-a1000`**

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
| Latency (median) | **19.853 ms** (rounds: 19.851, 19.855, 19.853 ms, 20 inferences per round) |
| Equivalent rate | **50.37 FPS** |
| Probe latency | 19.790 ms |
| NPU memory | 52.3 MiB (weights 3.7 MiB, internal 7.8 MiB, I/O 40.7 MiB) |
| Stability | 148 inferences in 5.00 s, 0 failures |
| `fastbev_m1` (each package once) | **35.177 ms / 28.43 FPS** |
| Model UID | `0xa106c803` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input.1` | 1x1024x200x200 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/fastbev_m1_3d-a1000/`, compiled from [`conversion/configs/a1000/fastbev_m1_3d-a1000/bev3d.yaml`](../../../conversion/configs/a1000/fastbev_m1_3d-a1000/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `fastbev_m1_3d.ModelGraph.bin` | 56 | `bfad4020b9e4489129fac7775a1e6af2d8dad6419671103a7db2712247825c08` |
| `fastbev_m1_3d.ModelGraph.bin.txt` | 770 | `f9f55ecc3dc81ac44e66051fa8c3a246cb6d36961e4ed7f5a3b3e3d8443b4bd5` |
| `fastbev_m1_3d.meta` | 4,372 | `f1f4e51da84dba727812ec6b8edef96720c6a801a1c18cf4ea56ba940ea3397e` |
| `fastbev_m1_3d.sdag.bin` | 41,216 | `4d95bd3134261761a7fff03a1847c4330ada98e0568fda6acb4eed4a15783601` |
| `weights.bin` | 3,926,848 | `d27f3997bd8860b82b9665c97bd404531252c22f46d7cb4176e6a48cbd242461` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 fastbev_m1
sh tools/benchmark.sh fastbev_m1 --chip a1000
```
