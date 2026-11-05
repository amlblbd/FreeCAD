# 顶部两侧六片小结构

完整模型 `B_pillar_stage5_top_details.FCStd`，用 `OpenTopDetails.FCMacro` 打开。验收以 `validation_top_details.json` 的 passed 为准。

参考内部点检查发现左右两侧三层结构有遗漏，14 个参考内部点均不在此前整件内。密集检查曾超时，改为每层四个候选点，仅保留参考内部点；该抽查能证明遗漏，不能代表整个顶部完整性。

新增 LeftTopPlate1～3 和 RightTopPlate1～3。左侧下表面 Z=588.438786、591.638786、593.438786 mm，右侧 Z=588.138786、591.638786、593.138786 mm。各自按参考面空间位置独立采样，Outline 存于文档；DatumX/Y/Z、Thickness、ConnectionAllowance 控制尺寸和位置，无面编号依赖。

恒厚 1 mm、全轮廓偏置 0.35 mm，简化拔模和细小圆角，同时扩大外露边缘。六片与局部壳体搭接分别约 6.33、6.65、6.34、4.05、4.59、4.05 mm³。局部融合和保存重开通过，整件布尔、重开、已有安装结构及 14 个遗漏点复核见验收记录。最终对象 ShellWithTopDetails 通过链接关联六片参数化结构。

复现依次通过 run.py 执行 audit_top_details.py、build_top_details_local.py、check_top_details_connection.py、assemble_top_details.py（超时 900 秒），最后用系统 Python 执行 archive_top_details.py。需要顶部筋整件及其验证记录、第四阶段原参考与壳体 BREP、同目录模块。

本轮只补齐确认的六片小结构，之后仍需进行第五阶段整体遗漏、尺寸及参数联动收尾检查。
