import os, sys
sys.path.insert(0, './work/bev_repos/Fast-BEV')
import torch
import torch.nn as nn
import onnx
from mmcv import Config
from mmcv.runner import load_checkpoint
from mmdet.models import build_detector
# Register FastBEV and its modules
import mmdet3d.models.detectors.fastbev
import mmdet3d.models.necks.m2bev_neck
import onnxsim
def export_to_onnx(model, inputs, path, opset_version=17):
    torch.onnx.export(model, inputs, path, opset_version=opset_version, do_constant_folding=True)
    m, ok = onnxsim.simplify(onnx.load(path))
    assert ok
    onnx.save(m, path)

variants = [
    ('m0', 'configs/fastbev/exp/paper/fastbev_m0_r18_s256x704_v200x200x4_c192_d2_f4.py',
     './work/pretrained/53_fastbev/fastbev_m0_r18_s256x704_v200x200x4_c192_d2_f4/epoch_20.pth', (256, 704)),
    ('m1', 'configs/fastbev/exp/paper/fastbev_m1_r18_s320x880_v200x200x4_c192_d2_f4.py',
     './work/pretrained/53_fastbev/fastbev_m1_r18_s320x880_v200x200x4_c192_d2_f4/epoch_20.pth', (320, 880)),
    ('m2', 'configs/fastbev/exp/paper/fastbev_m2_r34_s256x704_v200x200x4_c224_d4_f4.py',
     './work/pretrained/53_fastbev/fastbev_m2_r34_s256x704_v200x200x4_c224_d4_f4/epoch_20.pth', (256, 704)),
    ('m4', 'configs/fastbev/exp/paper/fastbev_m4_r50_s320x880_v250x250x6_c256_d6_f4.py',
     './work/pretrained/53_fastbev/fastbev_m4_r50_s320x880_v250x250x6_c256_d6_f4/epoch_20.pth', (320, 880)),
    ('m5', 'configs/fastbev/exp/paper/fastbev_m5_r50_s512x1408_v250x250x6_c256_d6_f4.py',
     './work/pretrained/53_fastbev/fastbev_m5_r50_s512x1408_v250x250x6_c256_d6_f4/epoch_20.pth', (512, 1408)),
]

os.makedirs('./work/model/FASTBEV/onnx', exist_ok=True)
os.chdir('./work/bev_repos/Fast-BEV')

class FastBEV2D(nn.Module):
    def __init__(self, m):
        super().__init__()
        self.backbone = m.backbone
        self.neck = m.neck
        self.has_fuse_list = hasattr(m, 'neck_fuse_0')
        self.multi_scale_id = m.multi_scale_id
        if self.has_fuse_list:
            self.fuses = nn.ModuleList([getattr(m, f'neck_fuse_{i}') for i in range(len(m.multi_scale_id))])
        else:
            self.neck_fuse = m.neck_fuse
            self.multi_scale_id = m.multi_scale_id
    def forward(self, img):
        feats = self.neck(self.backbone(img))
        if self.has_fuse_list:
            outs = []
            for f, msid in zip(self.fuses, self.multi_scale_id):
                target_sz = feats[msid].shape[-2:]
                cat_feats = torch.cat([
                    feats[i] if feats[i].shape[-2:] == target_sz else
                    torch.nn.functional.interpolate(feats[i], size=target_sz, mode='bilinear', align_corners=False)
                    for i in range(len(feats))
                ], dim=1)
                outs.append(f(cat_feats))
            return tuple(outs)
        else:
            return self.neck_fuse(feats[0])

class FastBEV3D(nn.Module):
    def __init__(self, m):
        super().__init__()
        self.fuse = m.neck_3d.fuse
        self.model = m.neck_3d.model
        self.bbox_head = m.bbox_head
    def forward(self, bev_feat):
        x = bev_feat
        if self.fuse is not None:
            x = self.fuse(x)
        x = self.model(x)
        cls_score, bbox_pred, dir_cls_preds = self.bbox_head([x])
        return tuple(cls_score + bbox_pred + dir_cls_preds)


def replace_syncbn(module):
    for name, child in module.named_children():
        if isinstance(child, nn.SyncBatchNorm):
            bn = nn.BatchNorm2d(child.num_features, child.eps, child.momentum, child.affine, child.track_running_stats)
            bn.weight.data.copy_(child.weight.data)
            bn.bias.data.copy_(child.bias.data)
            bn.running_mean.data.copy_(child.running_mean.data)
            bn.running_var.data.copy_(child.running_var.data)
            setattr(module, name, bn)
        else:
            replace_syncbn(child)

for name, cfg_p, ckpt_p, (H, W) in variants:
    cfg = Config.fromfile(cfg_p)
    m = build_detector(cfg.model)
    load_checkpoint(m, ckpt_p, map_location='cpu')
    replace_syncbn(m)
    m.eval()
    m2d = FastBEV2D(m).eval()
    export_to_onnx(m2d, (torch.randn(1, 3, H, W),), f'./work/model/FASTBEV/onnx/fastbev_{name}_2d.onnx', opset_version=17)
    in_ch_3d = m.neck_3d.fuse.in_channels if m.neck_3d.fuse is not None else cfg.model.neck_3d.in_channels
    nv = cfg.model.n_voxels[0] if isinstance(cfg.model.n_voxels[0], (list, tuple)) else cfg.model.n_voxels
    nx, ny = nv[0], nv[1]
    m3d = FastBEV3D(m).eval()
    export_to_onnx(m3d, (torch.randn(1, in_ch_3d, nx, ny),), f'./work/model/FASTBEV/onnx/fastbev_{name}_3d.onnx', opset_version=17)
    print(f'EXPORTED fastbev_{name}_2d.onnx & fastbev_{name}_3d.onnx OK', flush=True)
