# 第五阶段：第七条横向加强筋

运行 `OpenSevenRibs.FCMacro` 打开 `B_pillar_stage5_seven_ribs.FCStd`。整件输出为 `ShellWithSevenRibs`，新增特征为 `SeventhTransverseRib`；局部文档为 `B_pillar_stage5_seventh_rib_local.FCStd`。

按空间位置筛选并独立采样 Z=566.638786 mm 的参考筋面，轮廓保存在 `seventh_rib_profile.json`，创建后存入文档 `Outline` 属性。重算不依赖参考文件或面编号，前六条筋及公共模板保持不变。

| 参数 | 默认值 |
| --- | --- |
| DatumX / DatumY / DatumZ | 70 / 0 / 566.638786 mm |
| Thickness | 1 mm，向正 Z 挤出 |
| ConnectionAllowance | 0.35 mm，整个轮廓向外偏置 |
| Outline | 本高度独立采样的相对 XY 点列 |

继续采用约 3 mm 目标间距的折线轮廓和恒定厚度，不复制细小拔模与圆角。偏置同时扩大外露边缘及尖端；大幅改变高度后需重新匹配壳体。

局部实体、融合、保存重开和厚度 1→1.2 mm 重算通过有效闭合单实体与增强布尔检查。与壳体搭接约 35.87 mm³。X=20、40、65、90、120、150、175、193 mm 八处抽查搭接长度约 0.28～0.31 mm，新增材料探针通过；这些离散检查不代表整条根部连续精度测量。

参考对照见 `seventh_rib_comparison.png`。整件融合、保存重开、五处钥匙孔中心、两个定位柱根部及文件/源码哈希见 `validation_seventh_rib.json`。整件默认体积数值限制仍按 `RIGHT_RETURN.md` 记录。

复现依赖第六条筋整件、`validation_sixth_rib.json`、第四阶段参考及壳体 BREP 和同目录模块：

```powershell
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py prepare_seventh_rib.py --timeout 180
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py build_seventh_rib_local.py --timeout 600
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py check_seventh_rib_connection.py --timeout 300
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py assemble_seventh_rib.py --timeout 900
.pixi/envs/default/python.exe aiModule/gpt6ModelingTest/test/stage5_mounts/preview_seventh_rib.py
python aiModule/gpt6ModelingTest/test/stage5_mounts/archive_seventh_rib.py
```

累计七条独立横向筋；下一项回补 Z≈275.88 mm 横向筋，随后处理下部两组候选及其他方向结构。第五阶段仍在进行，完整进度见 `PROGRESS.md`。
