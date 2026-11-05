# 竖向筋整合

运行 `OpenVerticalRib.FCMacro` 打开 `B_pillar_stage5_vertical_rib.FCStd`，最终输出为 `ShellWithVerticalRib`，新增特征为 `VerticalRib`。验收以 `validation_vertical_rib.json` 的 passed 为准。

参考成对面位于 X=-173.18744／-172.18744 mm。局部轮廓 XY 对应全局 YZ，厚度沿全局 +X。DatumX/Y/Z 默认 -173.18744/0/0 mm，Thickness 默认 1 mm，ConnectionAllowance 默认 0.35 mm；Outline 存储独立采样点列，重算不依赖参考面编号。改变基准位置后需重新核对连接。

原始轮廓与工程壳体仅搭接约 0.123 mm³。采用整个轮廓向外偏置 0.35 mm 后，局部搭接约 22.68 mm³；Z=15、25、35、45、55、65 mm 六处沿 Y 检查搭接长度为 0.31～0.37 mm。整体偏置同时扩大外露边缘，属于工程简化；这些抽查不能等同于连续全根部精度测量。

局部厚度 1→1.2 mm 修改、融合及保存重开通过。整件布尔、保存重开、五处钥匙孔及两处定位柱根部结果归档于验证记录。阶段四拟合偏差及默认整件 BREP 体积积分限制继续保留。

复现：通过同目录 run.py 依次运行 check_vertical_connection.py（--timeout 300）、assemble_vertical_rib.py（--timeout 900），再用系统 Python 运行 archive_vertical_rib.py。需要上一版斜筋整件及验证记录、vertical_rib_profile.json、第四阶段壳体 BREP 和同目录模块。

下一项核对 Z≈591.64 mm 顶部候选，随后开展结构遗漏、主要尺寸和参数联动的收尾检查。
