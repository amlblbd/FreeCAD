# 第五阶段：上部异形座前伸十字定位柱

运行 `OpenUpperPost.FCMacro` 打开 `B_pillar_stage5_upper_post.FCStd`。整件输出为 `ShellWithUpperPost`，新增特征为 `UpperForwardPost`。局部文件 `B_pillar_stage5_upper_post_local.FCStd` 中的 `UpperSeatWithPost` 用于单独查看座体和定位柱连接。

参考确认该柱为实心十字截面，末端收尖，与右下座定位柱同类。复用原 `ClipPost.Post` 几何模板，通过独立命名的 `UpperForwardPost` 关联 `UpperAsymmetricMount`，不会覆盖右下座原有定位柱。定位和尺寸均通过属性及表达式控制，无面编号引用。

| 参数 | 默认值 / 作用 |
| --- | --- |
| DatumX / DatumY / DatumZ | 53.344469 / -8.716769 / 545.655362 mm，随上部座十字接口位置联动 |
| Angle | 47.36°，随上部座接口角度联动 |
| BaseSpan / BaseThickness | 9.696 / 2.35 mm，随上部座接口尺寸联动 |
| Projection / ShoulderDistance | 20 / 12 mm，向负 Y 伸出，12 mm 后开始明显收尖 |
| TipSpan / TipThickness | 5 / 2 mm |
| ArmDraft / WallDraft | 1° / 0.5° |
| RootEmbed | 2.5 mm，随上部座板厚联动 |
| RootAllowance | 0.1 mm，埋入端每侧附加连接余量 |

柱根填实上一版保留的十字接口；该接口不是最终要求畅通的孔。钥匙孔继续保持畅通。埋入端的附加余量是稳定融合的工程处理，不声称逐面复制参考根部。

Y=-9、-15、-20.7、-24、-28.7 mm 五个参考截面的 12 顶点对比中，最大距离约 0.0016 mm；这只是指定截面顶点对比，不代表整件全表面误差。参考灰线与重建蓝线见 `upper_post_comparison.png`。

局部验证包括：有效闭合单实体、增强布尔、伸出长度 20→22 mm 重算、上部座 CrossX 增加 1 mm 后柱体跟随移动 1 mm、柱根约 5.81 mm³ 正体积搭接、柱根填实、钥匙孔畅通及保存重开。整件验证检查五个座的钥匙孔中心和上下两个定位柱根部，并进行融合与保存重开检查。详细结果、源码和文档哈希见 `validation_upper_post.json`。

复现依赖上一版第五座体的局部及整件文档、`validation_upper.json`、第四阶段参考 BREP 与同目录模块：

```powershell
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py inspect_upper_clip.py --timeout 300
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py build_upper_post_local.py --timeout 600
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py assemble_upper_post.py --timeout 900
.pixi/envs/default/python.exe aiModule/gpt6ModelingTest/test/stage5_mounts/preview_upper_post.py
python aiModule/gpt6ModelingTest/test/stage5_mounts/archive_upper_post.py
```

本次保留已有五个座体和右下座细节，继续沿用已接受的工程拟合简化。整件默认体积数值问题仍见 `RIGHT_RETURN.md`，不将其作为精确物理量。本阶段尚未全部完成；下一项为上部座下缘浅凸台，其后处理回转连接和其他局部结构、独立加强筋。
