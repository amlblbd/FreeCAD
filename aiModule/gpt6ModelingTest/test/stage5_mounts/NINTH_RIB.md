# 第五阶段：第九条横向加强筋

运行 `OpenNineRibs.FCMacro` 打开 `B_pillar_stage5_nine_ribs.FCStd`。整件输出为 `ShellWithNineRibs`，新增特征为 `NinthTransverseRib`，局部文档为 `B_pillar_stage5_ninth_rib_local.FCStd`。最终验收以 `validation_ninth_rib.json` 的 `passed` 为准。

按空间位置独立提取 Z=145.638786 mm 的参考筋面，按约 3 mm 目标间距采样，保存为 `ninth_rib_profile.json`。创建后点列存入文档的 `Outline`，重算不依赖参考面编号或参考文件。前八条筋及公共模块保持不变。

| 参数 | 默认值 |
| --- | --- |
| DatumX / DatumY / DatumZ | 70 / 0 / 145.638786 mm |
| Thickness | 1 mm，向正 Z 挤出 |
| ConnectionAllowance | 0.35 mm，整个轮廓向外偏置 |
| Outline | 本高度独立采样的相对 XY 点列 |

继续采用恒厚、折线轮廓与简化小圆角。偏置同时扩大外露边缘及尖端；大幅移动高度后需重新核对壳体连接。局部支撑窗口按筋体 X 范围扩展，覆盖本高度约 X=-95～156 mm 的轮廓。

局部实体、厚度 1→1.2 mm 变更、融合及保存重开通过有效闭合单实体和增强布尔检查。壳体搭接体积约 123.90 mm³。X=-85、-60、-30、0、40、80、115、145 mm 八处连接抽查的搭接长度约 0.36～0.48 mm，新增材料探针通过。离散检查不表示连续全轮廓精度测量。

参考对照见 `ninth_rib_comparison.png`；整件融合、保存重开、五处钥匙孔中心、两个定位柱根部及文件/源码哈希归档于 `validation_ninth_rib.json`。整件默认 BREP 体积数值限制继续按 `RIGHT_RETURN.md` 记录。

复现依赖第八条筋整件、`validation_eighth_rib.json`、第四阶段参考及壳体 BREP 和同目录模块：

本轮首次验收脚本中的孔高度属性名被文本替换误改，已修复。已保存整件通过 `verify_ninth_saved.py` 单独完成重开、重算、增强布尔及安装结构复核；该脚本也纳入源码哈希。正常复现可直接使用下方修正后的装配脚本。

```powershell
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py prepare_ninth_rib.py --timeout 180
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py build_ninth_rib_local.py --timeout 600
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py check_ninth_rib_connection.py --timeout 300
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py assemble_ninth_rib.py --timeout 900
.pixi/envs/default/python.exe aiModule/gpt6ModelingTest/test/stage5_mounts/preview_ninth_rib.py
python aiModule/gpt6ModelingTest/test/stage5_mounts/archive_ninth_rib.py
```

下一项核对 Z≈116.06 mm 的下部复杂横向筋，再辨认竖向、斜向及端部候选。第五阶段尚未整体验收。
