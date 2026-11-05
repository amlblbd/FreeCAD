# 第五阶段：第三条横向加强筋

运行 `OpenThreeRibs.FCMacro` 打开 `B_pillar_stage5_three_ribs.FCStd`。整件输出为 `ShellWithThreeRibs`，新增特征为 `ThirdTransverseRib`。局部文档为 `B_pillar_stage5_third_rib_local.FCStd`。

本次按空间位置提取 Z=388.638786 mm 的参考筋面，独立采样轮廓，保存在 `third_rib_profile.json`。创建后点列进入 FreeCAD 的 `Outline` 属性，重算无需原参考文件；无面编号引用。采用既有 `TransverseRib.Rib` 几何类，前两条筋及共享模块保持不变。

| 参数 | 默认值 |
| --- | --- |
| DatumX / DatumY / DatumZ | 70 / 0 / 388.638786 mm |
| Thickness | 1 mm，向正 Z 挤出 |
| ConnectionAllowance | 0.35 mm，整个轮廓向外偏置 |
| Outline | 本高度独立采样的相对 XY 点列 |

沿用首件工程简化：约 3 mm 目标间距的折线轮廓、恒定厚度，不复制细小拔模和圆角；偏置同时扩大外露边缘及尖端。高度改变后需重新匹配壳体轮廓。

局部筋体、融合、保存重开及厚度 1→1.2 mm 重算通过有效闭合单实体和增强布尔检查。壳体搭接约 69.77 mm³；X=-15、0、30、60、90、120、150、170 mm 八处抽查搭接长度约 0.32～0.41 mm，新增材料探针通过。离散抽查不代表整条根部的连续精度测量。

`third_rib_comparison.png` 对照参考、筋体与局部壳体。整件融合、保存重开、五处钥匙孔中心和两个定位柱根部检查及哈希见 `validation_third_rib.json`。整件默认体积数值限制仍按 `RIGHT_RETURN.md` 记录。

复现依赖第二条筋整件、`validation_second_rib.json`、第四阶段参考与壳体 BREP，以及同目录模块：

```powershell
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py prepare_third_rib.py --timeout 180
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py build_third_rib_local.py --timeout 600
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py check_third_rib_connection.py --timeout 300
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py assemble_third_rib.py --timeout 900
.pixi/envs/default/python.exe aiModule/gpt6ModelingTest/test/stage5_mounts/preview_third_rib.py
python aiModule/gpt6ModelingTest/test/stage5_mounts/archive_third_rib.py
```

当前累计完成三条横向筋，完整进度见 `PROGRESS.md`。下一条计划为 Z≈442.64 mm 的横向筋。
