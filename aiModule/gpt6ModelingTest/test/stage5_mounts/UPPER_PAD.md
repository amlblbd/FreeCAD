# 第五阶段：上部异形座下缘浅凸台

运行 `OpenUpperPad.FCMacro` 打开 `B_pillar_stage5_upper_pad.FCStd`。新增参数化特征为 `UpperFrontPad`，整件输出为 `ShellWithUpperPad`。局部文档 `B_pillar_stage5_upper_pad_local.FCStd` 中的 `UpperSeatWithPad` 可用于单独查看连接。

本次保留五个座体、两个前伸十字柱及右下座已完成细节，补建上部座左侧下缘浅凸台。前端参考平面边界与右下座对应面平移 (-73,+5,+474.3) mm 后一致，参考顶点到平移参考面的最大距离约 1.14e-13 mm。这是参考之间的同类识别，不代表重建精度。

上部参考根部的圆滑过渡与右下座有差异。本次沿用工程简化：用分段斜面替代小圆角，在板厚内补回局部连接桥，填补先前简化辅助槽切除的凸台根部材料。此处理会改变辅助槽局部轮廓，不作为根部圆角的精确复刻。前端主要轮廓和 1.5 mm 伸出长度保留。

| 参数 | 默认值 / 作用 |
| --- | --- |
| DatumX / DatumY / DatumZ | 51.81256 / -8.716769 / 524.938786 mm，表达式跟随 UpperAsymmetricMount |
| OffsetX | -9.5 mm，相对上部座基准 |
| Width / Height | 3.656 / 4.5 mm |
| TopWidth | 1.45 mm |
| Projection | 1.5 mm，向负 Y 前伸 |
| FrontInset | 0.8 mm，前端收缩 |
| Embed | 2.5 mm，表达式跟随上部座 Wall |
| RootBridge | 0.8 mm，向左补回连接材料 |

复用原 `LowerPad.Pad` 几何类，但使用独立对象名称和指向上部座的表达式，无面编号依赖；右下浅凸台模块及其文档不改写。

局部通过有效闭合单实体、增强布尔、前伸 1.5→2 mm 参数重算、参考材料探针、约 3.375 mm³ 正体积搭接以及保存重开检查。整件验证五处钥匙孔中心畅通及两个定位柱根部填实，并检查融合及保存重开。记录、文件和源码哈希见 `validation_upper_pad.json`。

`upper_pad_comparison.png` 为灰色参考与蓝色重建的三视图，包含内部补料部分；根部轮廓简化在图中可见，没有宣称全表面误差指标。整件默认体积数值问题继续按 `RIGHT_RETURN.md` 记录，不用默认体积差作精确增量验收。

复现依赖上一版上部定位柱的局部/整件文档、`validation_upper_post.json`、第四阶段参考 BREP 和同目录模块：

```powershell
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py build_upper_pad_local.py --timeout 600
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py assemble_upper_pad.py --timeout 900
.pixi/envs/default/python.exe aiModule/gpt6ModelingTest/test/stage5_mounts/preview_upper_pad.py
python aiModule/gpt6ModelingTest/test/stage5_mounts/archive_upper_pad.py
```

下一项为上部座右侧下缘回转连接。其余局部结构及独立加强筋仍待处理，第五阶段尚未全部完成。
