English | [简体中文](./README_cn.md)

# Fast-BEV

Supported platforms: **NX-3000-D008-M** and **NX-5000-D016-M**.

Multi-camera 3D object detection with Fast-BEV (M0, M1, M2, M4, M5), compiled for the NPU as a 2D image part and a 3D BEV part. The models are compiled with BSTNNX 8.3.1 for both platforms. This repository provides the compiled packages, Python and C++ samples, conversion configs and test reports.

## Overview

- **Task**: Multi-camera 3D detection
- **Paper**: https://arxiv.org/abs/2301.12511
- **Upstream**: [Sense-GVT/Fast-BEV](https://github.com/Sense-GVT/Fast-BEV)
- **Toolchain**: BSTNNX 8.3.1 (`8.3.1-de1720ad`)
- **Board runtime**: libbsnnrt 0.13.0
Training code is not part of this repository.

### Deployment notes

- Parts: `2d` (backbone + FPN + fusion) and `3d` (BEV encoder + FreeAnchor3D head), connected by voxel back-projection on the host.
- The runtime samples run every compiled part on the NPU and report the raw output tensors. Camera geometry, view transformation (BEV pooling) and 3D decoding are host-side steps of the upstream pipeline and are not part of this repository.

### Upstream pretrained weights

- Official checkpoints (M0–M5): https://github.com/Sense-GVT/Fast-BEV (Model Zoo links in upstream README)

## Supported models

| Model | Task | Input | Parts | NX-3000-D008-M (FPS) | NX-5000-D016-M (FPS) |
|-|-|-|-:|-:|-:|
| `fastbev_m0` | Multi-camera 3D detection | 1x3x256x704 | 2 | 34.49 ([1](benchmarks/a1000/fastbev_m0_2d-a1000/bev3d.md) + [2](benchmarks/a1000/fastbev_m0_3d-a1000/bev3d.md)) | 74.14 ([1](benchmarks/c1200/fastbev_m0_2d-c1200/bev3d.md) + [2](benchmarks/c1200/fastbev_m0_3d-c1200/bev3d.md)) |
| `fastbev_m1` | Multi-camera 3D detection | 1x3x320x880 | 2 | 28.43 ([1](benchmarks/a1000/fastbev_m1_2d-a1000/bev3d.md) + [2](benchmarks/a1000/fastbev_m1_3d-a1000/bev3d.md)) | 61.93 ([1](benchmarks/c1200/fastbev_m1_2d-c1200/bev3d.md) + [2](benchmarks/c1200/fastbev_m1_3d-c1200/bev3d.md)) |
| `fastbev_m2` | Multi-camera 3D detection | 1x3x256x704 | 2 | 24.38 ([1](benchmarks/a1000/fastbev_m2_2d-a1000/bev3d.md) + [2](benchmarks/a1000/fastbev_m2_3d-a1000/bev3d.md)) | 50.96 ([1](benchmarks/c1200/fastbev_m2_2d-c1200/bev3d.md) + [2](benchmarks/c1200/fastbev_m2_3d-c1200/bev3d.md)) |
| `fastbev_m4` | Multi-camera 3D detection | 1x3x320x880 | 2 | 9.77 ([1](benchmarks/a1000/fastbev_m4_2d-a1000/bev3d.md) + [2](benchmarks/a1000/fastbev_m4_3d-a1000/bev3d.md)) | 19.53 ([1](benchmarks/c1200/fastbev_m4_2d-c1200/bev3d.md) + [2](benchmarks/c1200/fastbev_m4_3d-c1200/bev3d.md)) |
| `fastbev_m5` | Multi-camera 3D detection | 1x3x512x1408 | 2 | 7.35 ([1](benchmarks/a1000/fastbev_m5_2d-a1000/bev3d.md) + [2](benchmarks/a1000/fastbev_m5_3d-a1000/bev3d.md)) | 14.25 ([1](benchmarks/c1200/fastbev_m5_2d-c1200/bev3d.md) + [2](benchmarks/c1200/fastbev_m5_3d-c1200/bev3d.md)) |

The benchmark counts each package once and returns raw tensors. The image stage uses one camera input. Repeated calls for other views, host geometry and decoding are excluded.

Each package runs with random inputs and batch size 1. After one warm-up, a monotonic clock on the board measures only `bsnn_run` and `bsnn_wait`. Input copies, explicit memory synchronization and CPU pre- and post-processing are excluded. Each of three rounds averages N calls. The reported latency is the median of the three round means. Equivalent FPS is 1000 divided by latency in milliseconds. Single-package rates use the unrounded latency. Split-model sums use the displayed millisecond values. Stability is measured separately. For split models, each package contributes its independently measured latency once. This sum excludes inter-stage processing and repeated calls. It does not measure full task throughput. [Method](./evaluator/README.md)

## Model packages

| Platform | Model | Package directories (execution order) | Size | Config | Report |
|-|-|-|-:|-|-|
| NX-3000-D008-M | `fastbev_m0` | `fastbev_m0_2d-a1000` → `fastbev_m0_3d-a1000` | 14.9 MiB | [1](conversion/configs/a1000/fastbev_m0_2d-a1000/bev3d.yaml) [2](conversion/configs/a1000/fastbev_m0_3d-a1000/bev3d.yaml) | [1](benchmarks/a1000/fastbev_m0_2d-a1000/bev3d.md) [2](benchmarks/a1000/fastbev_m0_3d-a1000/bev3d.md) |
| NX-5000-D016-M | `fastbev_m0` | `fastbev_m0_2d-c1200` → `fastbev_m0_3d-c1200` | 14.9 MiB | [1](conversion/configs/c1200/fastbev_m0_2d-c1200/bev3d.yaml) [2](conversion/configs/c1200/fastbev_m0_3d-c1200/bev3d.yaml) | [1](benchmarks/c1200/fastbev_m0_2d-c1200/bev3d.md) [2](benchmarks/c1200/fastbev_m0_3d-c1200/bev3d.md) |
| NX-3000-D008-M | `fastbev_m1` | `fastbev_m1_2d-a1000` → `fastbev_m1_3d-a1000` | 14.9 MiB | [1](conversion/configs/a1000/fastbev_m1_2d-a1000/bev3d.yaml) [2](conversion/configs/a1000/fastbev_m1_3d-a1000/bev3d.yaml) | [1](benchmarks/a1000/fastbev_m1_2d-a1000/bev3d.md) [2](benchmarks/a1000/fastbev_m1_3d-a1000/bev3d.md) |
| NX-5000-D016-M | `fastbev_m1` | `fastbev_m1_2d-c1200` → `fastbev_m1_3d-c1200` | 14.9 MiB | [1](conversion/configs/c1200/fastbev_m1_2d-c1200/bev3d.yaml) [2](conversion/configs/c1200/fastbev_m1_3d-c1200/bev3d.yaml) | [1](benchmarks/c1200/fastbev_m1_2d-c1200/bev3d.md) [2](benchmarks/c1200/fastbev_m1_3d-c1200/bev3d.md) |
| NX-3000-D008-M | `fastbev_m2` | `fastbev_m2_2d-a1000` → `fastbev_m2_3d-a1000` | 28.0 MiB | [1](conversion/configs/a1000/fastbev_m2_2d-a1000/bev3d.yaml) [2](conversion/configs/a1000/fastbev_m2_3d-a1000/bev3d.yaml) | [1](benchmarks/a1000/fastbev_m2_2d-a1000/bev3d.md) [2](benchmarks/a1000/fastbev_m2_3d-a1000/bev3d.md) |
| NX-5000-D016-M | `fastbev_m2` | `fastbev_m2_2d-c1200` → `fastbev_m2_3d-c1200` | 28.0 MiB | [1](conversion/configs/c1200/fastbev_m2_2d-c1200/bev3d.yaml) [2](conversion/configs/c1200/fastbev_m2_3d-c1200/bev3d.yaml) | [1](benchmarks/c1200/fastbev_m2_2d-c1200/bev3d.md) [2](benchmarks/c1200/fastbev_m2_3d-c1200/bev3d.md) |
| NX-3000-D008-M | `fastbev_m4` | `fastbev_m4_2d-a1000` → `fastbev_m4_3d-a1000` | 37.6 MiB | [1](conversion/configs/a1000/fastbev_m4_2d-a1000/bev3d.yaml) [2](conversion/configs/a1000/fastbev_m4_3d-a1000/bev3d.yaml) | [1](benchmarks/a1000/fastbev_m4_2d-a1000/bev3d.md) [2](benchmarks/a1000/fastbev_m4_3d-a1000/bev3d.md) |
| NX-5000-D016-M | `fastbev_m4` | `fastbev_m4_2d-c1200` → `fastbev_m4_3d-c1200` | 37.6 MiB | [1](conversion/configs/c1200/fastbev_m4_2d-c1200/bev3d.yaml) [2](conversion/configs/c1200/fastbev_m4_3d-c1200/bev3d.yaml) | [1](benchmarks/c1200/fastbev_m4_2d-c1200/bev3d.md) [2](benchmarks/c1200/fastbev_m4_3d-c1200/bev3d.md) |
| NX-3000-D008-M | `fastbev_m5` | `fastbev_m5_2d-a1000` → `fastbev_m5_3d-a1000` | 37.6 MiB | [1](conversion/configs/a1000/fastbev_m5_2d-a1000/bev3d.yaml) [2](conversion/configs/a1000/fastbev_m5_3d-a1000/bev3d.yaml) | [1](benchmarks/a1000/fastbev_m5_2d-a1000/bev3d.md) [2](benchmarks/a1000/fastbev_m5_3d-a1000/bev3d.md) |
| NX-5000-D016-M | `fastbev_m5` | `fastbev_m5_2d-c1200` → `fastbev_m5_3d-c1200` | 37.6 MiB | [1](conversion/configs/c1200/fastbev_m5_2d-c1200/bev3d.yaml) [2](conversion/configs/c1200/fastbev_m5_3d-c1200/bev3d.yaml) | [1](benchmarks/c1200/fastbev_m5_2d-c1200/bev3d.md) [2](benchmarks/c1200/fastbev_m5_3d-c1200/bev3d.md) |

The model packages are stored in this repository under `model/<chip>/<package>/` and can be used on the board right after cloning. Run `sh tools/verify.sh --chip <chip> <model>` to check every file against the SHA256 in `manifest.yaml`.

## Layout

```text
.
├── README.md / README_cn.md
├── LICENSE                                # MIT
├── manifest.yaml                          # model index and per-file SHA256
├── model/<chip>/<package>/                # compiled model packages
├── conversion/                            # export scripts and compile configs
├── benchmarks/<chip>/<package>/<task>.md  # per-package test report
├── runtime/{common,cpp,python}/           # Python and C++ samples, shared headers
├── evaluator/                             # benchmark and accuracy instructions
├── test_data/                             # sample inputs and reference outputs
├── tools/                                 # zoo.py, verify / run / benchmark scripts, bsnn_bench
```

## Quick start

Requirements on the board: libbsnnrt 0.13.0 with PyBSNN, Python 3 with numpy, opencv-python and PyYAML, and g++ / CMake for the C++ sample.

Check the board installation with `python3 -c "import pybsnn"`. To install PyBSNN, obtain a wheel matching the board image, Python ABI and libbsnnrt from the corresponding SDK release. Copy it to the board. The repository does not include a wheel.

```bash
read -r -p "PyBSNN wheel path: " PYBSNN_WHEEL
sh tools/install_pybsnn.sh "$PYBSNN_WHEEL"
```

```bash
# On the board, from the repository root (use --chip a1000 on NX-3000-D008-M)
python3 tools/zoo.py list
sh tools/verify.sh --chip c1200 fastbev_m0
sh tools/run.sh fastbev_m0 --chip c1200
sh tools/benchmark.sh fastbev_m0 --chip c1200

# Python sample (PyBSNN)
(cd runtime/python && python3 pybsnn_demo.py)

# C++ sample (native build on the board)
sh tools/build.sh
(cd runtime/cpp && bash run_demo.sh)
```

To compile the models yourself, see [conversion/README.md](./conversion/README.md).

## License

The code and documentation in this repository are licensed under the MIT License, see [LICENSE](./LICENSE).

The models are derived from the third-party projects and datasets below. Use and redistribution of the compiled models must also follow their licenses:

| Component | Source | License |
|-|-|-|
| Model code and weights | [Sense-GVT/Fast-BEV](https://github.com/Sense-GVT/Fast-BEV) | No license file in the upstream repository |
| Training data | [nuScenes (CC BY-NC-SA 4.0)](https://www.nuscenes.org/terms-of-use) | CC BY-NC-SA 4.0 |
