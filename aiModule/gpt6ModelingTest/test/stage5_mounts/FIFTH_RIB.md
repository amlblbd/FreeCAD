# 第五阶段：第五条横向加强筋

运行 `OpenFiveRibs.FCMacro` 打开 `B_pillar_stage5_five_ribs.FCStd`。整件输出为 `ShellWithFiveRibs`，新增特征为 `FifthTransverseRib`。局部文档为 `B_pillar_stage5_fifth_rib_local.FCStd`。

本次独立采样 Z=472.638786 mm 的参考筋面，轮廓保存在 `fifth_rib_profile.json`，并写入文档 `Outline` 属性。重算无需原参考文件或面编号；前四条筋与公共模板保持不变。

| 参数 | 默认值 |
| --- | --- |
| DatumX / DatumY / DatumZ | 70 / 0 / 472.638786 mm |
| Thickness | 1 mm，向正 Z 挤出 |
| ConnectionAllowance | 0.35 mm，整个轮廓向外偏置 |
| Outline | 本高度独立采样的相对 XY 点列 |

沿用约 3 mm 目标间距的折线轮廓和恒定厚度，未复制细小拔模与圆角。偏置同时扩大外露边缘及尖端；大幅修改高度后需重新匹配壳体。

局部筋体、壳体融合、保存重开及厚度 1→1.2 mm 重算通过有效闭合单实体与增强布尔检查。壳体搭接约 85.26 mm³；X=0、20、45、70、100、130、160、180 mm 八处抽查搭接长度约 0.30～0.35 mm，新增材料探针通过。离散抽查不代表连续精度测量。

参考对照见 `fifth_rib_comparison.png`。整件融合、保存重开、五处钥匙孔中心及两个定位柱根部检查、源码及文件哈希见 `validation_fifth_rib.json`。整件默认体积数值限制继续按 `RIGHT_RETURN.md` 记录。

复现依赖第四条筋整件、`validation_fourth_rib.json`、第四阶段参考与壳体 BREP，以及同目录模块：

```powershell
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py prepare_fifth_rib.py --timeout 180
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py build_fifth_rib_local.py --timeout 600
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py check_fifth_rib_connection.py --timeout 300
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py assemble_fifth_rib.py --timeout 900
.pixi/envs/default/python.exe aiModule/gpt6ModelingTest/test/stage5_mounts/preview_fifth_rib.py
python aiModule/gpt6ModelingTest/test/stage5_mounts/archive_fifth_rib.py
```

累计完成五条独立横向筋。完整进度见 `PROGRESS.md`；下一项为 Z≈501.64 mm 横向筋，第五阶段尚未全部完成。
