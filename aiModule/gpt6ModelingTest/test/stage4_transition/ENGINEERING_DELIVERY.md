# 第四阶段工程工作版

本版响应降低拟合要求、优先推进的要求，将可用整件冻结为后续工作基线。它不表示新版局部耳部已经成功融合，也不表示严格复现验收通过。

打开 `OpenEngineering.FCMacro`，默认只显示整件主模型。FreeCAD 文件为 `B_pillar_stage4_engineering.FCStd`，另提供仅含主模型的 `B_pillar_stage4_engineering.step`。

主模型沿用此前已通过闭合、单实体及增强布尔检查的整件，保留原文档中的参考、参数表和阶段 3 内容。其历史耳根检查有 7/8 个参考内部点未覆盖，距离约 0.20～1.50 mm。本次接受该已知拟合不足，以避免继续阻塞后续工作；这些采样值不是全表面误差上限。

`EngineeringLocalRepairs` 分组保存新版左右局部件，默认隐藏。左侧通过 343 点材料检查；右侧通过 386 点原有检查，但新增接缝检查有 12/300 点不一致，最大约 2.832 mm。它们没有融合进当前主模型，不能将局部检查结果归于主模型。显示局部件前应隐藏主模型，避免把叠加显示误认为融合完成。

本轮尝试整件布尔替换和沿分段边界缝合，仍出现无效输入或未闭合边，因此未采用这些结果。为了控制时间成本，暂停继续追求该融合方案。完整参数关联、局部精度提升和新版耳部整件融合列为后续改进项。

验收口径见 [PRACTICAL_ACCEPTANCE.md](PRACTICAL_ACCEPTANCE.md)，本次保存重开、实体、孔洞及局部件检查结果见 [engineering_checkpoint.json](validation/engineering_checkpoint.json)。原严格检查记录不覆盖、不改判。

在现有工作区复现打包：`python aiModule/gpt6ModelingTest/test/stage4_transition/run.py package_practical.py --timeout 900`。该命令需要历史整件 FCStd 和当前 `work/left_corner_join_fixed.brep`、`work/right_seam_8_fixed.brep`；属于已有检查点的重新打包，不是右侧从原始 STEP 全量重建的一键流程。校验记录保存这些输入的哈希。
