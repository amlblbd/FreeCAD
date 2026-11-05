# 第五阶段：第八条横向加强筋

运行 `OpenEightRibs.FCMacro` 打开 `B_pillar_stage5_eight_ribs.FCStd`。整件输出为 `ShellWithEightRibs`，新增特征为 `EighthTransverseRib`；局部文档为 `B_pillar_stage5_eighth_rib_local.FCStd`。最终验收以 `validation_eighth_rib.json` 的 `passed` 为准。

按空间位置独立提取 Z=275.878517 mm 的参考筋面，约 3 mm 目标间距采样。轮廓保存在 `eighth_rib_profile.json`，创建后存入文档 `Outline` 属性，重算不依赖参考文件或面编号。前七条筋及公共模块保持不变。

| 参数 | 默认值 |
| --- | --- |
| DatumX / DatumY / DatumZ | 70 / 0 / 275.878517 mm |
| Thickness | 1 mm，向正 Z 挤出 |
| ConnectionAllowance | 0.35 mm，整个轮廓向外偏置 |
| Outline | 本高度独立采样的相对 XY 点列 |

沿用恒厚、折线轮廓及简化小圆角的工程标准。偏置也扩大外露边缘和尖端；大幅移动高度后需重新核对壳体连接。局部支撑窗口根据当前筋体 X 范围扩展，覆盖本高度向左延伸的端部。

局部实体、融合、厚度 1→1.2 mm 变更及保存重开通过闭合单实体与增强布尔检查。壳体搭接体积约 66.19 mm³；X=-35、-15、10、40、70、100、130、155 mm 八处抽查的搭接长度约 0.32～0.42 mm；新增材料探针通过。离散检查不代表连续全轮廓精度测量。

对照图为 `eighth_rib_comparison.png`。整件融合、保存重开、五处钥匙孔中心及两个定位柱根部检查、输入输出和源码哈希归档于 `validation_eighth_rib.json`。整件默认 BREP 体积数值限制继续按 `RIGHT_RETURN.md` 记录。

复现依赖第七条筋整件和 `validation_seventh_rib.json`、第四阶段参考与壳体 BREP 及同目录模块：

```powershell
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py prepare_eighth_rib.py --timeout 180
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py build_eighth_rib_local.py --timeout 600
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py check_eighth_rib_connection.py --timeout 300
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py assemble_eighth_rib.py --timeout 900
.pixi/envs/default/python.exe aiModule/gpt6ModelingTest/test/stage5_mounts/preview_eighth_rib.py
python aiModule/gpt6ModelingTest/test/stage5_mounts/archive_eighth_rib.py
```

下一项为 Z≈145.64 mm 横向筋，随后核对 Z≈116.06 mm 及其他方向候选结构。第五阶段尚未整体验收。
