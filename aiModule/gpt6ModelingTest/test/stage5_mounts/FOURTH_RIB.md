# 第五阶段：第四条横向加强筋

运行 `OpenFourRibs.FCMacro` 打开 `B_pillar_stage5_four_ribs.FCStd`。整件输出为 `ShellWithFourRibs`，新增特征为 `FourthTransverseRib`。局部文档为 `B_pillar_stage5_fourth_rib_local.FCStd`。

本次按空间位置筛选 Z=442.638786 mm 的参考筋面，独立采样实际轮廓，保存在 `fourth_rib_profile.json`。点列创建后存入文档的 `Outline` 属性，重算不依赖原参考文件或面编号。前三条筋及公共 `TransverseRib.Rib` 模板保持不变。

| 参数 | 默认值 |
| --- | --- |
| DatumX / DatumY / DatumZ | 70 / 0 / 442.638786 mm |
| Thickness | 1 mm，向正 Z 挤出 |
| ConnectionAllowance | 0.35 mm，整个轮廓向外偏置 |
| Outline | 本高度独立采样的相对 XY 点列 |

沿用已接受的工程简化：约 3 mm 目标采样间距、折线轮廓及恒定厚度，未复制细小拔模与圆角。连接余量也扩大外露边缘和尖端，不是仅加在埋入根部；大幅改变高度后需重新匹配壳体轮廓。

局部筋体、壳体融合、保存重开及厚度 1→1.2 mm 重算均通过有效闭合单实体与增强布尔检查。与壳体搭接约 81.71 mm³；X=-5、15、40、65、95、125、155、178 mm 八处抽查搭接长度约 0.26～0.37 mm，新增材料探针通过。离散抽查不代表整条根部的连续精度测量。

`fourth_rib_comparison.png` 对照参考、重建筋与局部壳体。整件融合、保存重开、五处钥匙孔中心及两个定位柱根部检查，以及输入输出和源码哈希，见 `validation_fourth_rib.json`。整件默认体积数值限制仍按 `RIGHT_RETURN.md` 记录。

复现依赖第三条筋整件、`validation_third_rib.json`、第四阶段参考与壳体 BREP，以及同目录模块：

```powershell
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py prepare_fourth_rib.py --timeout 180
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py build_fourth_rib_local.py --timeout 600
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py check_fourth_rib_connection.py --timeout 300
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py assemble_fourth_rib.py --timeout 900
.pixi/envs/default/python.exe aiModule/gpt6ModelingTest/test/stage5_mounts/preview_fourth_rib.py
python aiModule/gpt6ModelingTest/test/stage5_mounts/archive_fourth_rib.py
```

累计四条独立横向筋；完整进度见 `PROGRESS.md`。下一项为 Z≈472.64 mm 横向筋，第五阶段尚未全部完成。
