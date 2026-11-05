# 第五阶段：第六条横向加强筋

运行 `OpenSixRibs.FCMacro` 打开 `B_pillar_stage5_six_ribs.FCStd`。整件输出为 `ShellWithSixRibs`，新增特征为 `SixthTransverseRib`。局部文档为 `B_pillar_stage5_sixth_rib_local.FCStd`。

本次独立采样 Z=501.638786 mm 参考筋面的实际轮廓，保存在 `sixth_rib_profile.json` 并写入文档 `Outline` 属性。重算无需参考文件或面编号，前五条筋与公共模板不修改。局部壳体裁剪范围适当加宽，覆盖该高度右端连接区域。

| 参数 | 默认值 |
| --- | --- |
| DatumX / DatumY / DatumZ | 70 / 0 / 501.638786 mm |
| Thickness | 1 mm，向正 Z 挤出 |
| ConnectionAllowance | 0.35 mm，整个轮廓向外偏置 |
| Outline | 本高度独立采样的相对 XY 点列 |

继续采用约 3 mm 目标间距的折线轮廓与恒定厚度，不复制细小拔模和圆角。连接余量同时扩大外露边缘和尖端；大幅修改高度后需重新匹配壳体。

局部筋体、壳体融合、保存重开及厚度 1→1.2 mm 重算通过有效闭合单实体与增强布尔检查。壳体搭接约 68.58 mm³；X=5、25、50、75、105、135、165、185 mm 八处抽查搭接长度约 0.24～0.31 mm，新增材料探针通过。离散抽查不代表整条根部连续精度测量。

参考对照见 `sixth_rib_comparison.png`。整件融合、保存重开、五处钥匙孔中心及两个定位柱根部检查、文件与源码哈希见 `validation_sixth_rib.json`。整件默认体积数值限制继续按 `RIGHT_RETURN.md` 记录。

复现依赖第五条筋整件、`validation_fifth_rib.json`、第四阶段参考与壳体 BREP，以及同目录模块：

```powershell
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py prepare_sixth_rib.py --timeout 180
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py build_sixth_rib_local.py --timeout 600
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py check_sixth_rib_connection.py --timeout 300
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py assemble_sixth_rib.py --timeout 900
.pixi/envs/default/python.exe aiModule/gpt6ModelingTest/test/stage5_mounts/preview_sixth_rib.py
python aiModule/gpt6ModelingTest/test/stage5_mounts/archive_sixth_rib.py
```

累计六条独立横向筋。下一项为 Z≈566.64 mm 横向筋，之后回补下部三组候选；完整进度见 `PROGRESS.md`，第五阶段尚未全部完成。
