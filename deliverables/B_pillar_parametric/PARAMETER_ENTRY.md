# 统一参数入口

运行 `OpenParameters.FCMacro` 打开 `B_pillar_parameter_entry.FCStd` 并进入 Parameters 表格。只修改 C 列黄色单元格，保留参数别名和对象名；修改后重算。长度请保留 mm 单位，负坐标用 `=-12.716769 mm` 这样的表达式。表格名称与别名参与表达式绑定，请勿随意重命名。

本轮为“第一项：整理统一参数入口”，共集中 180 个输入。默认值沿用上一交付，原始交付文件保留。单元格、别名、目标属性和初始值的完整对应关系见 `parameter_map.json`。

可直接查阅的单元格索引见 [PARAMETER_INDEX.md](PARAMETER_INDEX.md)。C 列以外为名称、单位、目标和修改说明，不是额外尺寸输入。

## 常用参数

| 表中名称 | 用途 | 修改后需要检查 |
| --- | --- | --- |
| DatumX/Y/Z | 各安装座、水平筋、竖向筋、顶部小片的位置 | 壳体搭接、相邻结构和功能位置 |
| HoleDiameter | 五个安装孔的直径；默认 9.2 mm，表达式转换为孔半径 | 孔周剩余材料及槽口，参考拔模仍未重建 |
| Wall | 安装座壁厚 | 定位柱嵌入、凸台连接及整件融合 |
| Depth、RootOverlap | 安装座深度和根部搭接 | 根部不得悬空或过度侵入壳体 |
| HoleHeight、SlotMouthWidth、SlotNeckWidth、SlotNeckHeight | 孔口及槽口尺寸 | 功能通道、孔周材料 |
| Thickness | 各筋和顶部小片厚度 | 连接和间隙；斜筋过渡不会自动随厚度改形 |
| ConnectionAllowance | 轮廓连接余量 | 同时扩大外露边缘，不仅作用于根部 |
| Projection、ShoulderDistance、TipSpan、TipThickness | 定位柱伸出和端部尺寸 | 配合空间及端部形状 |
| OffsetX、Width、Height、TopWidth、FrontInset、Embed、RootBridge | 浅凸台尺寸与连接 | 与安装座的搭接 |
| BackDepth、FrontPlateDepth、RootOverlap、WidthScale | 回转连接尺寸 | 实体有效性及局部连接 |
| EndOverlap | 斜筋过渡两端搭接 | 两端实际连接 |

## 对象分组对应

- TypicalMount：右侧典型座；MiddleMount：中部座；LowerMount：下部座。
- AsymmetricMount：右下异形座；UpperAsymmetricMount：上部异形座。
- ForwardPost / UpperForwardPost：上下定位柱；LowerFrontPad / UpperFrontPad：上下浅凸台。
- RightLowerReturn / UpperRightReturn：上下回转连接。
- TypicalTransverseRib、Second～TenthTransverseRib、TopTransverseRib：各高度水平筋，查看 DatumZ 区分。
- VerticalRib：竖向筋；LowerObliqueRib / LowerObliqueTransition：下部斜筋及过渡。
- LeftTopPlate1～3 / RightTopPlate1～3：顶部左右小结构。

原有从安装座驱动定位柱、凸台、回转连接的表达式保留，不另设竞争输入。表内同名参数按对象独立设置，不代表所有筋或安装座必须采用相同数值。未集中暴露的高级参数仍位于对应对象属性中。

## 主体与壳体的明确限制

当前整件的 Stage4EngineeringShell 是阶段四几何快照，不包含可直接驱动主体外形和壳厚的上游参数链。因此本表将该范围标为 INFO，没有添加无效的“主体宽高/壳厚”输入。若要在此总装中修改主体外形或壳厚，需要另行接回阶段三/四生成链并验证附件连接，不能通过改本表实现。

筋的 Outline 是采样点列，斜筋的位置由其 Placement 控制，过渡部分保留测量端截面构造；这些也没有伪装成可任意变化的全局尺寸。

## 本轮验证与下一步

2026-11-05 补充：第二项代表性整件改参试验已通过，详见 [PARAMETER_TRIALS.md](PARAMETER_TRIALS.md)。默认文件仍保持本表初始值，带改值的试验副本单独保存。

验证表格输入与特征属性绑定、全部默认值保持一致、原有从属表达式保留，以及默认状态下整件重算、有效闭合单实体和保存重开。结果见 `validation_parameter_entry.json`。本轮不代表改动参数后的整件适配已通过；那属于已计划的第二项整件参数联动验证。

复现：`python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py build_parameter_entry.py --timeout 1800`，完成后运行同目录 `archive_parameter_entry.py`。
