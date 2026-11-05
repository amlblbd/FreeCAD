# 第五阶段：右下安装座下缘浅凸台

运行 `OpenLowerPad.FCMacro` 打开 `B_pillar_stage5_lower_pad.FCStd`。最新输出为 `ShellWithPad`；新增参数化特征为 `LowerFrontPad`。本次延续四个安装座和前伸十字定位柱，在右下座左侧下缘补建浅凸台。

参考位置约 X=124.81～128.47 mm、Z=50.64～55.14 mm，最前端 Y=-15.216769 mm。参考边缘有 0.5、0.8 mm 小圆角；本次按工程精度要求，用分段斜面代替这些圆角，保留前伸长度和主要轮廓，不追求逐面复刻。`pad_mount_comparison.png` 为参考灰线与重建蓝线的三个方向对照，包含根部补料，不能解读为全表面精度检验。

| 参数 | 默认值 / 作用 |
| --- | --- |
| DatumX/Y/Z | 由 AsymmetricMount 的基准位置表达式驱动 |
| OffsetX | -9.5 mm，相对座体 X 基准偏移 |
| Width / Height | 3.656 / 4.5 mm，主要轮廓宽高 |
| TopWidth | 1.45 mm，上缘宽度 |
| Projection | 1.5 mm，向负 Y 前伸 |
| FrontInset | 0.8 mm，前端轮廓收缩 |
| Embed | 2.5 mm，根部嵌入深度 |
| RootBridge | 0.8 mm，向左补回连接材料的宽度 |

上一版辅助槽简化切除覆盖了凸台背后的连接区，直接添加凸台会悬空。本版通过独立凸台特征在板厚范围内补回一段连接材料，与座体有正体积搭接；这是明确的局部工程修补，局部辅助槽轮廓因此改变。主钥匙孔保持畅通。既有座体模块和历史文档不覆盖修改。所有定位使用基准与尺寸，不引用易变化的面编号。

局部文件 `B_pillar_stage5_pad_local.FCStd` 中可查看 `SeatWithPad`。验证记录在 `validation_pad.json`：包含凸台、座体融合、整件融合、保存重开、前伸 1.5→2 mm 参数重算、正体积连接、参考材料探针和钥匙孔检查。源码哈希和输入文件哈希同时归档。

复现依赖上一版 `validation_post.json` 及其完整和局部 FreeCAD 文件、第四阶段参考 BREP，以及同目录 Python 模块：

```powershell
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py build_pad.py --timeout 900
.pixi/envs/default/python.exe aiModule/gpt6ModelingTest/test/stage5_mounts/preview_pad.py
python aiModule/gpt6ModelingTest/test/stage5_mounts/archive_pad.py
```

第五阶段尚未全部完成。下一项继续核对右下座右侧下缘细节，之后处理其余安装座和独立加强筋。本次未改变第四阶段已接受的工程拟合偏差。
