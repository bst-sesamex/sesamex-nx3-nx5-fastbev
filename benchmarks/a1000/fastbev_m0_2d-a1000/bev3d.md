# Fast-BEV · `fastbev_m0_2d-a1000`

Multi-camera 3D detection · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `fastbev_m0` · part 1 of 2 (`2d`)

Parts in execution order: **`fastbev_m0_2d-a1000`** → [`fastbev_m0_3d-a1000`](../../../benchmarks/a1000/fastbev_m0_3d-a1000/bev3d.md)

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
| Latency (median) | **9.121 ms** (rounds: 9.134, 9.121, 9.117 ms, 50 inferences per round) |
| Equivalent rate | **109.63 FPS** |
| Probe latency | 9.101 ms |
| NPU memory | 26.2 MiB (weights 11.1 MiB, internal 11.7 MiB, I/O 3.4 MiB) |
| Stability | 502 inferences in 5.00 s, 0 failures |
| `fastbev_m0` (each package once) | **28.993 ms / 34.49 FPS** |
| Model UID | `0x0faa3a40` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input.1` | 1x3x256x704 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/fastbev_m0_2d-a1000/`, compiled from [`conversion/configs/a1000/fastbev_m0_2d-a1000/bev3d.yaml`](../../../conversion/configs/a1000/fastbev_m0_2d-a1000/bev3d.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `fastbev_m0_2d.ModelGraph.bin` | 220 | `a56fbbbc51c831ab6c725d0dcea34e3a51745be59fe4c3e48b9b08c787c275b4` |
| `fastbev_m0_2d.ModelGraph.bin.txt` | 3,639 | `d080574d3704aa6bfc429c7e371f3308999660506d571e6d07da67157a6ff285` |
| `fastbev_m0_2d.meta` | 2,640 | `a001add05d5ed6c62e3e3d643bffb9f00fc08e0d2e2e4b97fcbb6d3e15a830c4` |
| `fastbev_m0_2d.sdag.bin` | 19,712 | `6ff893e7a802a19f082ebc1b6f3d6fa9e00a2f447f6c0bad7ddc4a1112368e36` |
| `weights.bin` | 11,606,528 | `4d395ad3738637a7f4247e6b8f8f721d8ddf72fffd93dc2a6a90d93601988e3d` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 fastbev_m0
sh tools/benchmark.sh fastbev_m0 --chip a1000
```
