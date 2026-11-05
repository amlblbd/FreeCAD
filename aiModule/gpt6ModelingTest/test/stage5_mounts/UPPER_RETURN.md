# 第五阶段：上部异形座右侧下缘回转连接

运行 `OpenUpperReturn.FCMacro` 打开 `B_pillar_stage5_upper_return.FCStd`。整件输出为 `ShellWithUpperReturn`，新增参数特征为 `UpperRightReturn`。局部文档 `B_pillar_stage5_upper_return_local.FCStd` 中的 `UpperSeatWithReturn` 用于查看座体与细节连接。

本次补建上部座前板到右侧壁的下缘回转连接，填补先前辅助槽简化造成的局部缺口。上部参考与右下对应结构并不完全相同，已从上部原始参考重新抽取五个截面，而非直接平移右下曲线。原 `RightLowerReturn.py` 和历史文档保持不变。

每个截面使用七个外轮廓控制点，以直纹放样近似圆滑参考。截面数据是相对于座体基准的数值，重算无需参考几何或面编号。内侧采用工程搭接边界，截面间及顶部保留分段接痕，不作为完整曲率连续复刻。

| 参数 | 默认值 / 作用 |
| --- | --- |
| DatumX/Y/Z | 61.31256 / -8.716769 / 524.938786 mm，随 UpperAsymmetricMount 基准联动 |
| Height | 5 mm，随 AuxSlotHeight 联动 |
| StartX / TopStartX | 5.319 / 6.65 mm，随 RightAuxStart / RightAuxTop 联动 |
| WidthScale | 1，已验证 1.05 的重算 |
| RootOverlap | 0.25 mm，向前板搭接 |
| BackDepth / FrontPlateDepth | 3.2 / 2.4 mm，侧壁及前板连接深度 |

Z=524.95、526.3、528.3、529.3、529.8 mm 五个截面各取 25 个参考外轮廓点，对重建局部截面的最大单向距离分别约 0.052、0.041、0.032、0.028、0.015 mm。这仅是指定外轮廓点的检查，不代表全表面双向误差。

`upper_return_sections.png` 对照灰色参考、红色虚线修改前、蓝色修改后。局部实体、融合、宽度修改、保存重开和材料探针均通过，座体搭接体积约 8.15 mm³。整件融合、保存重开、五处钥匙孔中心畅通及两个定位柱根部填实结果归档于 `validation_upper_return.json`。

本次继续沿用阶段四和已有阶段五工程简化；整件默认体积数值限制见 `RIGHT_RETURN.md`，不以默认整件体积差作精确增量验收。

复现依赖上一版上部浅凸台的局部与整件文件、`validation_upper_pad.json`、第四阶段参考 BREP 以及同目录模块：

```powershell
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py inspect_upper_return.py --timeout 300
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py build_upper_return_local.py --timeout 600
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py check_upper_return_fit.py --timeout 300
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py assemble_upper_return.py --timeout 900
.pixi/envs/default/python.exe aiModule/gpt6ModelingTest/test/stage5_mounts/preview_upper_return.py
python aiModule/gpt6ModelingTest/test/stage5_mounts/archive_upper_return.py
```

至此，上下两个异形座均已有主体、前伸十字柱、左下浅凸台和右下回转连接。第五阶段尚未全部完成；下一项先清点剩余背面结构，选择一条独立加强筋作典型重建。
