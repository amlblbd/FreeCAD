# 第五阶段：第十条横向加强筋

运行 `OpenTenRibs.FCMacro` 打开 `B_pillar_stage5_ten_ribs.FCStd`。整件输出为 `ShellWithTenRibs`，新增特征为 `TenthTransverseRib`；局部文档为 `B_pillar_stage5_tenth_rib_local.FCStd`。最终验收以 `validation_tenth_rib.json` 的 `passed` 为准。

空间筛选确认参考存在 Z=116.061537／117.061537 mm 的成对水平面，面积约 1159.97／1157.59 mm²，均为单轮廓。横向部分左端止于 X≈-66.76 mm。邻近斜向薄壁的平面范围约 X=-99.79～-69.69、Z=117.20～139.35 mm，作为后续独立候选；本轮不宣称完成横筋到斜筋的完整过渡。分类依据随验证记录归档。

| 参数 | 默认值 |
| --- | --- |
| DatumX / DatumY / DatumZ | 70 / 0 / 116.061537 mm |
| Thickness | 1 mm，向正 Z 挤出 |
| ConnectionAllowance | 0.35 mm，整个轮廓向外偏置 |
| Outline | 本高度独立采样的相对 XY 点列 |

轮廓以约 3 mm 目标间距独立采样，保存于 `tenth_rib_profile.json`，创建后存入 `Outline`。重算不依赖参考文件或面编号。前九条筋及公共模块保持不变。继续采用恒厚、折线轮廓和简化圆角；偏置同时扩大外露边缘与尖端，大幅移动高度后需重新验证连接。

局部实体、厚度 1→1.2 mm 变更、融合及保存重开通过有效闭合单实体与增强布尔检查。局部壳体搭接体积约 71.61 mm³。X=-55、-30、0、30、60、90、120、150 mm 八处抽查搭接长度约 0.37～0.57 mm，新增材料探针通过；离散检查不代表全轮廓连续精度测量。

参考对照见 `tenth_rib_comparison.png`。整件融合、保存重开、五处钥匙孔中心、两个定位柱根部及文件/源码哈希归档于 `validation_tenth_rib.json`。整件默认 BREP 体积数值限制继续按 `RIGHT_RETURN.md` 记录。

复现依赖第九条筋整件、`validation_ninth_rib.json`、第四阶段参考与壳体 BREP 和同目录模块：

```powershell
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py inspect_tenth_rib.py --timeout 180
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py prepare_tenth_rib.py --timeout 180
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py build_tenth_rib_local.py --timeout 600
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py check_tenth_rib_connection.py --timeout 300
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py assemble_tenth_rib.py --timeout 900
.pixi/envs/default/python.exe aiModule/gpt6ModelingTest/test/stage5_mounts/preview_tenth_rib.py
python aiModule/gpt6ModelingTest/test/stage5_mounts/archive_tenth_rib.py
```

初步横向筋清单共十组，本轮为最后一组。下一项优先核对邻近斜筋及其过渡，再处理竖向薄壁与顶部候选；第五阶段尚未整体验收。
