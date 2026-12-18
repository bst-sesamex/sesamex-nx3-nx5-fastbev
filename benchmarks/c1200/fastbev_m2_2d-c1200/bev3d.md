# Fast-BEV · `fastbev_m2_2d-c1200`

Multi-camera 3D detection · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `fastbev_m2` · part 1 of 2 (`2d`)

Parts in execution order: **`fastbev_m2_2d-c1200`** → [`fastbev_m2_3d-c1200`](../../../benchmarks/c1200/fastbev_m2_3d-c1200/bev3d.md)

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
| Latency (median) | **7.060 ms** (rounds: 7.073, 7.060, 7.058 ms, 50 inferences per round) |
| Equivalent rate | **141.65 FPS** |
| Probe latency | 7.054 ms |
| NPU memory | 45.4 MiB (weights 20.8 MiB, internal 21.2 MiB, I/O 3.4 MiB) |
| Stability | 666 inferences in 5.00 s, 0 failures |
| `fastbev_m2` (each package once) | **19.622 ms / 50.96 FPS** |
| Model UID | `0xdf5993ed` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input.1` | 1x3x256x704 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/fastbev_m2_2d-c1200/`, compiled from [`conversion/configs/c1200/fastbev_m2_2d-c1200/bev3d.yaml`](../../../conversion/configs/c1200/fastbev_m2_2d-c1200/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `fastbev_m2_2d.ModelGraph.bin` | 372 | `84779fb212ebc11343c7d849f6167075550e6b365f70513e72a358e4e207b230` |
| `fastbev_m2_2d.ModelGraph.bin.txt` | 6,347 | `c68519c23d93dd1f08706979618918bb0172ab606f7464b4439e72e73732631a` |
| `fastbev_m2_2d.meta` | 2,573 | `cb35419c4cf4408f50962e40263f222670f64add0b7fe9693924892a522a351c` |
| `fastbev_m2_2d.sdag.bin` | 34,816 | `3af65a5f2ad460f0860362c550056588cf8f5fbf67e4e0dce3a7827d515248d8` |
| `weights.bin` | 21,766,656 | `fcd07c8e5f546c0688a0521883f5cdd20d14dde52e9839fdd8c8e724b65a450f` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 fastbev_m2
sh tools/benchmark.sh fastbev_m2 --chip c1200
```
