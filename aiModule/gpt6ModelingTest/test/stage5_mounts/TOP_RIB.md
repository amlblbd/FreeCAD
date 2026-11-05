# 顶部横向筋

最新模型为 `B_pillar_stage5_top_rib.FCStd`，运行 `OpenTopRib.FCMacro` 打开，最终输出 `ShellWithTopRib`，新增特征 `TopTransverseRib`。验收以 `validation_top_rib.json` 的 passed 为准。

参考下表面位于 Z=591.638786 mm，上表面由 Z=592.638786 mm 的分段水平面及约 0.5° 斜面组成。本轮采用下表面独立采样轮廓、1 mm 恒厚与 0.35 mm 全轮廓余量，简化局部拔模和圆角；余量也扩大外露边缘。DatumX/Y/Z 默认 70/0/591.638786 mm，Outline 存于文档，重算不依赖面编号。

局部壳体搭接约 74.63 mm³，X=20、40、65、90、120、150、175、193 mm 八处根部搭接约 0.24～0.36 mm。材料探针 (100,26,592.138786) 位于筋内、壳外；首次使用的 Y=22 探针位于筋外，已按轮廓修正。厚度 1→1.2 mm、局部融合及保存重开通过；整件检查归档于验证记录。

这是一条此前待分类的顶部筋，不属于最初十组清单。它的完成不代表整个顶部区域全部复刻：勘察还发现两侧约 Z=588～594 mm 的小水平面，需在遗漏检查中判断是否已由边缘覆盖。

复现依次通过 run.py 执行 inspect_top_candidate.py、prepare_top_rib.py、build_top_rib_local.py、check_top_rib_connection.py、assemble_top_rib.py（整件超时 900 秒）；用 pixi Python 运行 preview_top_rib.py，最后用系统 Python 运行 archive_top_rib.py。输入依赖上一版竖向筋整件及验证记录、第四阶段参考和壳体 BREP、同目录模块。
