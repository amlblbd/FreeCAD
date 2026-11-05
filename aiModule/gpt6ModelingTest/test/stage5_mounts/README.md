# 第五阶段：背面安装结构与加强筋

最终可编辑交付包：工作区 `deliverables/B_pillar_parametric_2026-11-05.zip`。解压后阅读 `START_HERE.md`，运行 `OpenParameters.FCMacro`；独立目录和干净 FreeCADCmd 会话验证已通过。原始建模过程、试验和历史记录保留在本目录。

2026-11-05：第二项整件参数联动试验已通过，见 [PARAMETER_TRIALS.md](PARAMETER_TRIALS.md)。默认交付仍用 `OpenParameters.FCMacro` 打开；`OpenParameterTrial.FCMacro` 仅用于查看保留三项改值的试验副本。

2026-11-05：统一参数入口已完成。运行 `OpenParameters.FCMacro` 打开 `B_pillar_parameter_entry.FCStd` 并编辑 Parameters 表；说明见 [PARAMETER_ENTRY.md](PARAMETER_ENTRY.md)，索引见 [PARAMETER_INDEX.md](PARAMETER_INDEX.md)。默认整件重算及保存重开已通过，实际改参后的整件试验为下一项。

第五阶段已整理为工程交付基线：打开方式、已验证范围及限制见 [STAGE5_DELIVERY.md](STAGE5_DELIVERY.md)。当前模型仍为 `B_pillar_stage5_top_details.FCStd`，运行 `OpenTopDetails.FCMacro` 打开。以下保留历次交付记录。

最新交付：顶部两侧六片小结构已补齐并接入整件。运行 `OpenTopDetails.FCMacro` 打开 `B_pillar_stage5_top_details.FCStd`；说明见 [TOP_DETAILS.md](TOP_DETAILS.md)，进度以 [PROGRESS.md](PROGRESS.md) 顶部为准。

最新交付：顶部横向筋已接入整件，运行 `OpenTopRib.FCMacro` 打开 `B_pillar_stage5_top_rib.FCStd`。说明见 [TOP_RIB.md](TOP_RIB.md)，完整进度以 [PROGRESS.md](PROGRESS.md) 顶部为准。以下保留历史交付记录。

2026-11-04 最新交付：竖向筋已接入整件，运行 `OpenVerticalRib.FCMacro` 打开 `B_pillar_stage5_vertical_rib.FCStd`。参数与工程取舍见 [VERTICAL_RIB.md](VERTICAL_RIB.md)，当前进度以 [PROGRESS.md](PROGRESS.md) 顶部记录为准。下方保留历史交付说明。

2026-10-23 最新交付：下部斜筋及过渡已接入整件，运行 `OpenObliqueRib.FCMacro` 打开 `B_pillar_stage5_oblique_rib.FCStd`。验证见 `validation_oblique_rib.json`，当前进度以 [PROGRESS.md](PROGRESS.md) 顶部记录为准。

最新进展：十组横向筋清单中的水平筋体已完成，最新一条位于 Z≈116.06 mm；下部斜筋及过渡、竖向和端部候选仍待处理。完整进度见 [PROGRESS.md](PROGRESS.md)，最新打开方式及参数见 [TENTH_RIB.md](TENTH_RIB.md)，此前记录见 [NINTH_RIB.md](NINTH_RIB.md)、[EIGHTH_RIB.md](EIGHTH_RIB.md)、[SEVENTH_RIB.md](SEVENTH_RIB.md)、[SIXTH_RIB.md](SIXTH_RIB.md)、[FIFTH_RIB.md](FIFTH_RIB.md)、[FOURTH_RIB.md](FOURTH_RIB.md)、[THIRD_RIB.md](THIRD_RIB.md)、[SECOND_RIB.md](SECOND_RIB.md) 和 [FIRST_RIB.md](FIRST_RIB.md)。

此前安装座交付：上部回转连接见 [UPPER_RETURN.md](UPPER_RETURN.md)，上部浅凸台见 [UPPER_PAD.md](UPPER_PAD.md)，上部定位柱见 [UPPER_POST.md](UPPER_POST.md)，第五个座体主体见 [UPPER_MOUNT.md](UPPER_MOUNT.md)。右下座回转连接见 [RIGHT_RETURN.md](RIGHT_RETURN.md)，左下浅凸台见 [LOWER_PAD.md](LOWER_PAD.md)，前伸十字定位柱见 [FORWARD_POST.md](FORWARD_POST.md)。异形座主体记录见 [ASYMMETRIC_MOUNT.md](ASYMMETRIC_MOUNT.md)，前三件记录见 [LOWER_MOUNT.md](LOWER_MOUNT.md) 和 [MIDDLE_MOUNT.md](MIDDLE_MOUNT.md)。下文保留首件安装座说明。

首件选用右侧钥匙孔式安装座，基准坐标为 X=134.31256、Y=-12.716769、Z=411.338786 mm。该结构与中部 X≈15.313、Z≈301.239 mm 的安装座相近，适合作为后续复用模板。本轮只处理这一件，其余安装座、独立加强筋及其他局部结构留待后续对话逐个完成。

## 打开与修改

在 FreeCAD 运行 `OpenStage5.FCMacro`。整件文件为 `B_pillar_stage5_first_mount.FCStd`；局部文件为 `B_pillar_stage5_typical_mount.FCStd`，局部 STEP 为 `B_pillar_stage5_typical_mount.step`。宏会加载同目录 `MountFeature.py`，请将模块与文档一起保留，否则独立 Python 特征不能重新计算。

`TypicalMount` 是可编辑参数的安装座，`Stage4EngineeringShell` 是第四阶段工程壳体快照，`ShellWithTypicalMount` 是两者的 `Part::Fuse`，尺寸修改后重算即可更新融合。`ReferenceMount` 仅为对照，默认隐藏。查看局部时隐藏整件，显示 `TypicalMount` 并选择后缩放到选择对象。

| 参数 | 默认值 | 用途 |
| --- | --- | --- |
| DatumX / DatumY / DatumZ | 134.31256 / -12.716769 / 411.338786 mm | 安装座基准位置，允许负坐标 |
| FrontWidth / FrontHeight | 14.804502 / 15.302251 mm | 前端基准轮廓宽高 |
| Wall | 2.5 mm | 前板及侧壁名义厚度 |
| Depth | 26.613871 mm | 从前端到靠壳基准面的名义深度 |
| RootOverlap | 0.8 mm | 靠壳端搭接量 |
| RootSlopeX / RootSlopeZ | -0.1664 / 0.0383 | 靠壳基准斜面斜率 |
| Draft | 10° | 名义侧壁扩张角 |
| OuterRadius | 5 mm | 上部外轮廓圆角 |
| HoleRadius / HoleHeight | 4.6 / 8.2 mm | 钥匙孔圆部半径、圆心相对高度 |
| SlotMouthWidth / SlotNeckWidth / SlotNeckHeight | 8.76 / 5.4 / 3.45 mm | 下入口和颈部尺寸 |

所有生成几何由坐标与尺寸计算，无 `Face123` 等支撑引用。参考特征按空间范围提取；面编号只出现在诊断清单中，不参与重建。靠壳平面由几何射线位置估计，作为显式参数保存；大幅移动安装座时需重新设置深度和斜率，不会自动追踪任意位置的壳面。

## 工程范围与验证

已重建前板、钥匙孔和开口槽、两侧支撑壁及顶部连接壁。原参考中的小圆角、孔壁拔模、靠壳端台阶与局部变薄进行了简化，当前壁厚为名义参数，并非各处严格等距厚度。首件遵循前轮确定的工程推进原则，不追求所有小曲面严格复现。

局部验证包括闭合单实体、增强布尔检查、板厚从 2.5 改为 2.8 mm 后重算、基准 X 平移 10 mm 后几何跟随、保存重开、钥匙孔与槽口畅通、前板两侧材料保留。整件融合及保存重开结果见 `validation.json`。灰色参考与蓝色重建的对照见 `typical_mount_comparison.png`。

第四阶段主模型的已知耳部偏差仍然保留。本轮没有宣称其余安装结构已经完成，也没有添加参考中尚未确认的独立加强筋。

## 在当前工作区复现

依次运行 `python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py extract_typical.py`、`build_typical.py`、`check_interface.py`、`assemble_typical.py --timeout 900`（后三项同样通过 `run.py` 调用）。需要第四阶段工程 FCStd、`work/reference_for_sampling.brep` 和 `work/integrated_candidate.brep`。本目录 `run.py` 使用现有 FreeCAD 运行环境；预览由 `.pixi/envs/default/python.exe .../stage5_mounts/preview.py` 生成。
