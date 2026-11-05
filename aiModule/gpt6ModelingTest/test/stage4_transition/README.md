# 阶段 4：耳部过渡局部重建

用户已要求降低拟合要求并优先推进。当前工程工作版及打开方式见 [ENGINEERING_DELIVERY.md](ENGINEERING_DELIVERY.md)，验收口径见 [PRACTICAL_ACCEPTANCE.md](PRACTICAL_ACCEPTANCE.md)。它采用此前可用的闭合整件，新版左右耳部保留为独立件；以下严格验收状态仍保留作为技术记录。

本目录按“先验收局部，再接回整件”的顺序处理 Z40～55 mm 耳部过渡。原阶段 3、阶段 4 文档均作为只读输入；修复文件另存。

**当前尚未最终验收。** 整件闭合、BOP 和重开检查已通过，后续扩大检查发现耳根圆角仍有参考材料未覆盖。请以 [RESULT.md](RESULT.md) 和 `validation/review_status.json` 为准；`rebuild_manifest.json` 中的 passed 仅反映当时的闭合与采样门禁。

## 复现

左侧最新局部基线已通过完整重建及保存重开检查，执行 `python aiModule/gpt6ModelingTest/test/stage4_transition/rebuild_left_transition.py`。交付文件为 `B_pillar_stage4_left_transition_verified.FCStd`，343 个双向材料检查点无缺料或多料。范围与右侧待办见 [ROOT_PROGRESS.md](ROOT_PROGRESS.md)。以下命令复现较早的整件候选，不代表最新耳根修复已经完成。

在仓库根目录运行：

```powershell
python aiModule/gpt6ModelingTest/test/stage4_transition/rebuild.py
python aiModule/gpt6ModelingTest/test/stage4_transition/export_validation.py
```

使用仓库已有的 `build/debug/bin/FreeCADCmd.exe`、`.pixi/envs/default/Library` 中的 OpenCascade 和 `build/debug/CMakeCache.txt` 指定的 MSVC 编译器。无需修改或重编 FreeCAD。`build_kernel.py` 将专用拓扑修复工具编译到忽略的 `work/` 目录，记录源码及可执行文件校验和。

流水线依次执行：

1. 提取并检查六个独立平面挤出体：左右主侧壁、耳板侧壁、带矩形孔的横向端板。
2. 从现有外、内曲面建立 Z40～55 mm 的三个局部分区。
3. 重建右侧参考过渡面的边界，制作连接端板与侧壁的局部补体。
4. 局部移除后侧错误连接，分别接入三个独立构件；合并左侧短边、拆分右侧不连续交线。
5. 检查有效性、单实体、闭合、BOP 增强检查、材料见证点、截面完整性和矩形孔。
6. 局部全部通过后，将相同构造接回整件，复查保留曲面与材料覆盖。
7. 另存 FreeCAD 文档，重新打开并重算，再次检查整件和独立构件。

`work/rebuild_manifest.json` 是本次运行状态。任一步失败都会停止后续步骤。FreeCADCmd 的进程退出码不能单独证明成功：流水线同时检查结果文件的新鲜度和对应几何门禁。

## 模型与检查约定

坐标沿用现有局部坐标系，Z 为高度。主要替换区间为左侧 Z40～44.9 mm、右侧 Z40～47.5 mm，局部验收范围延伸至 Z55 mm。原始截面驱动曲面在替换区以外继续使用。

六个角色构件分别来自参考面 247/166（主侧壁）、249/159（耳板侧壁）、138/134（端板）。各构件按名义 2.5 mm 向内挤出。右侧连接补体来自参考面 153，重建边界后沿 −Z 扫掠 2.5 mm 并局部裁切；这是连接补体，不能把扫掠长度解读为曲面法向厚度。

左侧短边合并精度为 0.02 mm；右侧交线按 C1 连续性拆分。没有通过降低模型公差或关闭 BOP 检查来“通过”验收。

截线采用全部边的端点连接图验收，端点连接容差为 0.00001 mm。直接将求交边交给 `Part.Wire` 可能静默丢边，因此检查还要求每一条截边都被计入，且每个闭环节点的度数为 2。

原阶段 3 拟合曲面在左侧 Z44.84 mm、Y4 mm 的三个加密见证点存在原有偏差。只有候选距离与原局部模型距离一致、没有放大且低于 0.05 mm 时，才标记为“保留阶段 3 拟合差”；Z44/Z46 的 32 个主要材料见证点不适用此例外。具体测量保存在验收 JSON 中。

## 输出

通过全部检查后，`B_pillar_stage4_transition.FCStd` 为几何候选文件。`OpenTransition.FCMacro` 校验已归档验收清单及文件 SHA-256 后打开模型。最终整件是 **2.5 mm 的几何快照**，尚未接入截面参数或总壁厚参数的自动联动；独立角色构件及其参考模板保留在模型树中。

`work/` 存放中间 BREP、运行日志和试验记录，不作为交付模型的验收依据。仅 `rebuild.py` 中明确列出的流程用于生成候选；其余试验脚本记录失败方案或诊断过程。最终验收记录将归档到 `validation/`。
