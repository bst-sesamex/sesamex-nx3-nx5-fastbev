# Fast-BEV · `fastbev_m5_3d-c1200`

Multi-camera 3D detection · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `fastbev_m5` · part 2 of 2 (`3d`)

Parts in execution order: [`fastbev_m5_2d-c1200`](../../../benchmarks/c1200/fastbev_m5_2d-c1200/bev3d.md) → **`fastbev_m5_3d-c1200`**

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
| Latency (median) | **35.808 ms** (rounds: 35.795, 35.808, 35.814 ms, 20 inferences per round) |
| Equivalent rate | **27.93 FPS** |
| Probe latency | 35.826 ms |
| NPU memory | 207.7 MiB (weights 14.2 MiB, internal 99.4 MiB, I/O 94.2 MiB) |
| Stability | 105 inferences in 5.04 s, 0 failures |
| `fastbev_m5` (each package once) | **70.189 ms / 14.25 FPS** |
| Model UID | `0xb62eaab2` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input.1` | 1x1536x250x250 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/fastbev_m5_3d-c1200/`, compiled from [`conversion/configs/c1200/fastbev_m5_3d-c1200/bev3d.yaml`](../../../conversion/configs/c1200/fastbev_m5_3d-c1200/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `fastbev_m5_3d.ModelGraph.bin` | 56 | `bfad4020b9e4489129fac7775a1e6af2d8dad6419671103a7db2712247825c08` |
| `fastbev_m5_3d.ModelGraph.bin.txt` | 770 | `f9f55ecc3dc81ac44e66051fa8c3a246cb6d36961e4ed7f5a3b3e3d8443b4bd5` |
| `fastbev_m5_3d.meta` | 4,298 | `3b5f1da389b2c7646c93dfc8285a434417bbd9cb310b382b53ae418f317a8c6a` |
| `fastbev_m5_3d.sdag.bin` | 56,064 | `578804d6a626f010e8459e6babe998c733443fc5abe442edd1ce9aed9513a6bd` |
| `weights.bin` | 14,840,128 | `b74003f5098267d3ade99cfce039c8056d85567bec0e1254c583663289c51742` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 fastbev_m5
sh tools/benchmark.sh fastbev_m5 --chip c1200
```
