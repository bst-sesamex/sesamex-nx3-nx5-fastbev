# Fast-BEV · `fastbev_m0_2d-c1200`

Multi-camera 3D detection · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `fastbev_m0` · part 1 of 2 (`2d`)

Parts in execution order: **`fastbev_m0_2d-c1200`** → [`fastbev_m0_3d-c1200`](../../../benchmarks/c1200/fastbev_m0_3d-c1200/bev3d.md)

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
| Latency (median) | **4.586 ms** (rounds: 4.575, 4.590, 4.586 ms, 50 inferences per round) |
| Equivalent rate | **218.03 FPS** |
| Probe latency | 4.583 ms |
| NPU memory | 26.2 MiB (weights 11.1 MiB, internal 11.7 MiB, I/O 3.4 MiB) |
| Stability | 996 inferences in 5.00 s, 0 failures |
| `fastbev_m0` (each package once) | **13.488 ms / 74.14 FPS** |
| Model UID | `0x9b8db576` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input.1` | 1x3x256x704 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/fastbev_m0_2d-c1200/`, compiled from [`conversion/configs/c1200/fastbev_m0_2d-c1200/bev3d.yaml`](../../../conversion/configs/c1200/fastbev_m0_2d-c1200/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `fastbev_m0_2d.ModelGraph.bin` | 220 | `a56fbbbc51c831ab6c725d0dcea34e3a51745be59fe4c3e48b9b08c787c275b4` |
| `fastbev_m0_2d.ModelGraph.bin.txt` | 3,639 | `d080574d3704aa6bfc429c7e371f3308999660506d571e6d07da67157a6ff285` |
| `fastbev_m0_2d.meta` | 2,639 | `fa66e07af405b9fa4bd3e93dabb2c0d0884711506ad5ae3814428a3db080c23e` |
| `fastbev_m0_2d.sdag.bin` | 19,712 | `89cee59ed208ec1e0779d8f11f2d52dd3eba8779649d9de81cf5422ae5e2ed33` |
| `weights.bin` | 11,606,528 | `2e7d8129dd46eb85bb66aa96c1c1e597f0e9c8be0896cc5c0f06858d1c24770b` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 fastbev_m0
sh tools/benchmark.sh fastbev_m0 --chip c1200
```
