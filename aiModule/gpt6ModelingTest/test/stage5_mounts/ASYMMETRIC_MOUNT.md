# 第五阶段第四件：右下异形安装座主体

后续更新：前伸十字定位柱已单独重建并接入整件，见 [FORWARD_POST.md](FORWARD_POST.md)。复核确认前板十字开口是待填实的柱根接口，并非最终通孔。以下内容保留本版座体交付时的范围与记录。

整件文件为 `B_pillar_stage5_four_mounts.FCStd`，使用 `OpenFourMounts.FCMacro` 打开。本轮在前三个安装座的基础上增加右下异形座体，前板、钥匙孔、斜置十字槽、下部辅助缺口及支撑壁已重建。参考中向前伸出的卡接结构尚未重建，将作为下一项独立特征处理；文件名中的 four mounts 不表示第四件所有附件都已完成。

`AsymmetricMount` 控制异形座，`ShellWithFourMounts` 为整件输出。基准为 X=134.31256、Y=-13.716769、Z=50.638786 mm，X 基准穿过钥匙孔圆心，Z 基准位于前板底部。

| 参数 | 默认值与用途 |
| --- | --- |
| LeftWidth / RightWidth | 17.402251 / 7.402251 mm，前板左右宽度 |
| LeftHeight / PeakHeight / RightHeight | 25.225 / 26.109897 / 15.822 mm，不对称顶部轮廓 |
| PeakX | -7.5 mm，顶部峰点相对位置 |
| Wall / Draft | 2.5 mm / 10°，名义壁厚与扩张角 |
| HoleRadius / HoleHeight | 4.6 / 9.2 mm，钥匙孔圆部 |
| SlotMouthWidth / SlotNeckWidth / SlotNeckHeight | 9.692 / 5.4 / 4.4 mm，下入口 |
| CrossX / CrossHeight | -7.968091 / 20.716576 mm，十字槽中心 |
| CrossLength / CrossWidth / CrossAngle | 9.696 mm / 2.35 mm / 47.36° |
| CrossExit | 4 mm，十字槽向轮廓外延伸的构造余量 |
| AuxSlotX / AuxSlotWidth / AuxSlotHeight / AuxTaper | -10 / 4.681 / 5 / 1.6 mm，左侧辅助缺口 |
| RightAuxStart / RightAuxTop | 5.319 / 6.65 mm，右侧辅助缺口边界位置 |

## 靠壳连接

该位置不能用单一斜面可靠贴合。最终使用 `SupportShell` 对象关联进行实体裁切，关联对象是 `Stage4EngineeringShell`，没有引用具体面编号。先构建足够长的支撑壁，再按壳体实际外侧边界裁切。裁切范围随安装座包围盒确定，并检查壳体是否真正把范围内的前后空腔分开，防止错误删掉前板。

本件 `Depth=48 mm`、`RootOverlap=1 mm` 是裁切前的延伸量，不是成品深度或实际搭接厚度。成品靠壳端由 `SupportShell` 决定。大幅修改位置或尺寸若使局部裁切范围绕过壳体边缘，重算会报错，应重新评估位置和构造延伸量，而不是强行增大容差。

保留 `MountFeature.py`、`MountUnion.py`、`AsymmetricMount.py` 才能重新计算参数特征。前三件模板代码及交付文件保持不变。

## 验证与限制

局部检查包含有效闭合单实体、增强布尔检查、钥匙孔/十字槽/下方入口及辅助缺口畅通、前板左右材料点、板厚 2.5→2.8 mm 重算、保存重开。壳体外侧裁切区域的残余实体体积为零，座体与壳体存在实体接触。整件融合、保存重开结果与哈希见 `validation_asymmetric.json`。

灰色参考与蓝色重建对照见 `asymmetric_mount_comparison.png`，图中灰色向前突出而蓝色尚未覆盖的部分是待建卡接结构。局部文件为 `B_pillar_stage5_asymmetric_local.FCStd`。

继续采用工程精度：轮廓小圆角、孔壁拔模及局部台阶简化，壁厚为名义尺寸。第四阶段壳体已知偏差继续保留，当前尚未完成全部背面结构。

复现顺序：通过本目录 `run.py` 依次运行 `inspect_asymmetric.py`、`build_asymmetric_local.py --timeout 600`、`assemble_asymmetric.py --timeout 900`；再用工作区绘图 Python 执行 `preview_asymmetric.py`，最后运行 `archive_asymmetric.py`。需要三个安装座版本及其验证记录、第四阶段参考和壳体 BREP 检查点。
