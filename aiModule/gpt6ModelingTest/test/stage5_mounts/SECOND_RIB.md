# 第五阶段：第二条横向加强筋

运行 `OpenTwoRibs.FCMacro` 打开 `B_pillar_stage5_two_ribs.FCStd`。整件输出为 `ShellWithTwoRibs`；第二条筋为 `SecondTransverseRib`，首条筋仍为 `TypicalTransverseRib`。局部文档为 `B_pillar_stage5_second_rib_local.FCStd`。

本次从原始参考中按空间位置筛选 Z=358.638786 mm 的水平筋面，重新采样该处闭合轮廓，未将首条筋直接平移。新轮廓保存于 `second_rib_profile.json`，创建后存入文档的 `Outline` 属性。使用既有 `TransverseRib.Rib` 参数化类，公共模块及此前交付文件不修改。

| 参数 | 默认值 / 作用 |
| --- | --- |
| DatumX / DatumY / DatumZ | 70 / 0 / 358.638786 mm |
| Thickness | 1 mm，向正 Z 挤出 |
| ConnectionAllowance | 0.35 mm，整个平面轮廓向外偏置 |
| Outline | 该高度独立采样的相对 XY 点列 |

轮廓采用约 3 mm 目标间距的折线采样，保持恒定厚度，未重建细小拔模和圆角。0.35 mm 余量也会扩大外露边缘和尖端，并非只作用于根部。位置大幅改变时需重新匹配壳体轮廓，无参考面编号依赖。

局部筋体、壳体融合及保存重开通过有效闭合单实体与增强布尔检查。厚度从 1 改为 1.2 mm 后，体积同比例增长。与壳体搭接约 68.22 mm³，X=-20、0、30、60、90、120、150、168 mm 八处抽查搭接长度约 0.30～0.42 mm，新增材料探针通过。离散抽查不代表整条根部的连续精度验证。

`second_rib_comparison.png` 对照黑色参考边界、蓝色重建筋和灰色局部壳体。整件融合、保存重开、五处钥匙孔中心畅通及两个定位柱根部填实检查归档于 `validation_second_rib.json`，其中包含输入、输出、轮廓与源码哈希。整件默认体积限制继续沿用 `RIGHT_RETURN.md` 的记录。

复现依赖第一条筋整件和 `validation_rib.json`、第四阶段壳体及参考 BREP，以及同目录模块：

```powershell
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py prepare_second_rib.py --timeout 180
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py build_second_rib_local.py --timeout 600
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py check_second_rib_connection.py --timeout 300
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py assemble_second_rib.py --timeout 900
.pixi/envs/default/python.exe aiModule/gpt6ModelingTest/test/stage5_mounts/preview_second_rib.py
python aiModule/gpt6ModelingTest/test/stage5_mounts/archive_second_rib.py
```

目前已完成 Z≈336.64 和 358.64 mm 两条独立横向筋。初步候选清单见 `FIRST_RIB.md`，其中 358.638786 mm 项已在本次完成；其余 8 组横向筋候选及竖向、斜向薄壁仍待处理。下一项建议为 Z≈388.64 mm 的横向筋，第五阶段未全部完成。
