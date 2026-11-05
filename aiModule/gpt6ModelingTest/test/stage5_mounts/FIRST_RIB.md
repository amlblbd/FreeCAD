# 第五阶段：第一条独立横向加强筋

运行 `OpenFirstRib.FCMacro` 打开 `B_pillar_stage5_first_rib.FCStd`。整件输出为 `ShellWithFirstRib`，新增参数特征为 `TypicalTransverseRib`。局部文档 `B_pillar_stage5_rib_local.FCStd` 保留一段 6 mm 高壳体和筋体融合结果 `RibWithLocalShell`，便于查看连接。

首件选取参考下表面 Z=336.638786 mm、上表面 Z=337.638786 mm 的横向筋。它沿背面横跨约 X=-32～172 mm，轮廓为连续弯曲条带。通过空间位置、平面法向与面积筛选参考面，不固定面编号。

轮廓沿参考边界按不大于约 3 mm 的曲线长度间隔取样，生成闭合折线。`rib_profile.json` 保存相对于 (70,0,336.638786) mm 的点列；创建后点列存入 FreeCAD 的 `Outline` 属性，重算无需原始参考文件或外部 JSON。默认以恒定 1 mm 厚度挤出，未复制细小拔模和圆角。

| 参数 | 默认值 / 作用 |
| --- | --- |
| DatumX / DatumY / DatumZ | 70 / 0 / 336.638786 mm，独立空间基准 |
| Thickness | 1 mm，向正 Z 挤出 |
| ConnectionAllowance | 0.35 mm，整个平面轮廓向外偏置 |
| Outline | 相对于基准的 XY 点列，可编辑轮廓 |

连接余量会扩大整个轮廓，包括外露边缘及尖端，并非只加在埋入根部。使用交线方式连接偏置后的折线，避免细小圆弧产生过短边。这是使筋体稳定接入工程壳体的简化，不宣称全表面精度或逐面复制。改变筋的高度位置后，需针对该处壳体重新核对轮廓，不能把首件直接平移当作所有筋的成品。

局部筋体、壳体融合和保存重开均通过有效闭合单实体及增强布尔检查。厚度 1→1.2 mm 重算后体积按比例增长。与壳体搭接约 63.90 mm³；在 X=-20、0、30、60、90、120、150、168 mm 的八条 Y 向检查线上，搭接长度均为正，约 0.34～0.43 mm。另用内部材料点确认新增筋材不是已有壳体的重复显示。这些离散检查不等于整条根部逐点误差测量。

`rib_comparison.png` 对照黑色参考边界、蓝色重建筋和灰色局部壳体。整件融合、保存重开、五处钥匙孔中心和两个定位柱根部检查见 `validation_rib.json`。已有结构及共享模块保留不变。整件默认体积数值限制继续按 `RIGHT_RETURN.md` 记录。

## 剩余结构初步清点

以下为参考平面的几何筛选结果，尚非完整的全部结构清单。成对的近水平面相距约 1 mm，作为横向筋候选：

| 下表面 Z / mm | 当前状态 |
| --- | --- |
| 116.061537 | 待核对，靠近下部复杂结构 |
| 145.638786 | 待重建 |
| 275.878517 | 待重建 |
| 336.638786 | 本次首件 |
| 358.638786 | 建议下一件，核对新截面后复用模板 |
| 388.638786 | 待重建 |
| 442.638786 | 待重建 |
| 472.638786 | 待重建 |
| 501.638786 | 待重建 |
| 566.638786 | 待重建 |

Z≈591.638786 mm 另发现一片大水平面，需核对对应下表面及其是否属于端部结构。还发现 X≈-173.19/-172.19 mm 的竖向薄壁候选，以及下部 X≈-90、Z≈131 mm 的斜向薄壁候选，需分别区分加强筋与边缘结构。五个安装座与上下异形座的已交付细节见此前文档；本次不宣布第五阶段完成。

## 复现

依赖上一版上部回转连接整件、`validation_upper_return.json`、第四阶段壳体及参考 BREP 和同目录模块：

```powershell
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py inspect_ribs.py --timeout 300
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py prepare_rib_profile.py --timeout 180
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py build_rib_local.py --timeout 600
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py check_rib_connection.py --timeout 300
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py assemble_rib.py --timeout 900
.pixi/envs/default/python.exe aiModule/gpt6ModelingTest/test/stage5_mounts/preview_rib.py
python aiModule/gpt6ModelingTest/test/stage5_mounts/archive_rib.py
```
