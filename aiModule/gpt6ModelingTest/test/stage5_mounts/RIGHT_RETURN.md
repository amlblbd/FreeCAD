# 第五阶段：右下安装座右侧下缘回转连接

运行 `OpenRightReturn.FCMacro` 打开 `B_pillar_stage5_right_return.FCStd`。最新整件输出为 `ShellWithReturn`，新增参数特征为 `RightLowerReturn`。局部文件为 `B_pillar_stage5_return_local.FCStd`，其中 `SeatWithReturn` 是座体和各项细节的融合结果。

截面核对表明，这里是前板与侧壁之间的连续回转连接，不是另一只独立卡舌。上一版右辅助槽的简化切除留下了缺口。本次按参考截面的外侧曲线补回连接材料，右辅助槽的局部形状随之改变；主钥匙孔保持畅通。

采用五个高度截面、每个七个外轮廓采样点，构成分段直纹实体，近似参考的小圆角及自由曲面。参考点已经转换为相对座体的数值参数，不在重算时依赖参考面或面编号。内部搭接边界采用工程尺寸，尚未逐面拟合内部圆角。五个截面间以及顶部保留分段接痕，不作为曲率连续的精确复刻。

| 参数 | 默认值 / 作用 |
| --- | --- |
| DatumX/Y/Z | 表达式跟随 AsymmetricMount 基准 |
| Height | 5 mm，跟随 AuxSlotHeight |
| StartX / TopStartX | 5.319 / 6.65 mm，跟随 RightAuxStart / RightAuxTop |
| WidthScale | 1，外侧轮廓宽度倍率，已检查 1.05 的重算 |
| RootOverlap | 0.25 mm，向前板搭接 |
| BackDepth | 3.2 mm，向侧壁的连接深度 |
| FrontPlateDepth | 2.4 mm，前板连接区深度 |

截面对照图为 `right_return_sections.png`：灰色参考、红色虚线修改前、蓝色修改后。在 Z=50.65、52、54、55、55.5 mm 各取 25 个参考回转曲线点，与重建局部截面比较，最大单向距离约 0.050 mm。此结果只覆盖所列曲线采样点，不代表整件或所有曲面的双向误差。

局部实体、融合、保存重开及宽度参数修改均通过检查，与座体的搭接体积约 8.15 mm³。整件检查及文件哈希见 `validation_return.json`。原浅凸台版本与已有公共模块保留不变。

整件默认 BREP 体积统计出现异常：加料后从约 502739 变为 502087 mm³，不能据此判断删料。为此增加了实体差集与独立网格检查：旧件减新件的差集体积为 0，新件减旧件的新增体积约 49.63 mm³；0.1 mm 网格离散计算的体积增量约 49.46 mm³，与局部连接体扣除搭接后的约 49.57 mm³ 一致到 0.12 mm³ 内。这些结果支持材料被保留、异常来自整件体积数值计算的判断；本版不将默认整件体积用作精确物理量。详细差集和网格结果随验证记录归档。

初次整件材料审计在最后一项重复基体比较时中断，已完成的新旧整件差集结果保留。`finish_return_material.py` 核对原始文档哈希，并逐项比较嵌入基体与原基体的 BREP 拓扑及数值记号（仅容许 1e-10 绝对 / 1e-13 相对浮点舍入差），补齐验证。完成结果和实际最大数值差已归档；未重建或改写旧件。

复现依赖上一版浅凸台的局部和整件文档、`validation_pad.json`、第四阶段参考 BREP 及同目录 Python 模块：

```powershell
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py inspect_right_lower.py --timeout 300
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py build_return.py --timeout 900
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py check_return_fit.py --timeout 300
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py check_return_material.py --timeout 900
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py check_return_mesh_volume.py --timeout 300
.pixi/envs/default/python.exe aiModule/gpt6ModelingTest/test/stage5_mounts/preview_return.py
python aiModule/gpt6ModelingTest/test/stage5_mounts/archive_return.py
```

第五阶段尚未全部完成。右下座目前已有主体、十字定位柱、左下浅凸台和右下回转连接；后续转向上部异形安装座（参考约 X=55、Z=540 mm），再处理其余结构与独立加强筋。第四阶段已接受的工程拟合偏差继续保留。
