# 第五阶段：右下座体的前伸十字定位柱

通过 `OpenForwardPost.FCMacro` 打开 `B_pillar_stage5_forward_post.FCStd`。此版本保留四个安装座主体，并补建右下异形座向前伸出的十字定位柱。最终输出为 `ShellWithPost`，定位柱为 `ForwardPost`。

截面复核确认该前伸结构为实心十字截面，末端收尖。上一轮座体保留的十字开口是柱根接口，不是最终需要畅通的十字通孔。本轮填实接口并连接座体，钥匙孔仍保持畅通。旧的座体检查记录仅对应当时尚未加入定位柱的状态，不改写旧记录。

| 参数 | 默认值与作用 |
| --- | --- |
| DatumX / DatumY / DatumZ | 约 126.344469 / -13.716769 / 71.355362 mm，由座体表达式驱动 |
| Angle | 47.36°，跟随座体十字接口角度 |
| BaseSpan / BaseThickness | 9.696 / 2.35 mm，跟随座体十字接口尺寸 |
| Projection | 20 mm，向负 Y 方向的伸出长度 |
| ShoulderDistance | 12 mm，开始明显收尖的位置 |
| ArmDraft / WallDraft | 1° / 0.5°，根部至肩部的轮廓收缩角 |
| TipSpan / TipThickness | 5 / 2 mm，末端十字总宽及肋厚 |
| RootEmbed | 2.5 mm，跟随座体板厚 |
| RootAllowance | 0.1 mm，埋入端每侧附加连接余量 |

修改 `Projection` 等独立尺寸可直接重算。位置、角度、根部尺寸和埋入深度采用表达式关联 `AsymmetricMount`，没有面编号引用。`RootAllowance` 用于埋入端稳定连接，属于明确的工程处理，外露柱身按参考截面重建。

## 验证

参考 Y=-14、-20、-25.7、-29、-33.7 mm 的五个截面均为实心十字截面，每个截面 12 个顶点。重建对参考截面顶点的最大距离约 0.0016 mm；仅代表这些截面顶点对比，不是整件全表面误差。参考与重建对照见 `post_mount_comparison.png`。

局部验证包括有效闭合单实体、增强布尔、伸出长度 20→22 mm 的重算、座体十字中心 X 偏移 1 mm 后柱体跟随、柱根正体积搭接、柱根填实及钥匙孔畅通，以及保存重开。局部文件为 `B_pillar_stage5_post_local.FCStd`，其中 `SeatWithPost` 可用于单独查看连接。

整件融合及保存重开结果、输入与源码哈希见 `validation_post.json`。原四座体文档和公共模板源码保持不变。请保留同目录的 `MountFeature.py`、`MountUnion.py`、`AsymmetricMount.py`、`ClipPost.py` 以支持参数重算。

第五阶段尚未全部完成：异形座下缘小凸台/卡舌等细节仍需核对，其余安装座与独立加强筋仍待逐项重建。第四阶段已知工程拟合偏差继续保留。

复现命令：

```powershell
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py inspect_clip.py --timeout 300
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py build_post_local.py --timeout 600
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py assemble_post.py --timeout 900
.pixi/envs/default/python.exe aiModule/gpt6ModelingTest/test/stage5_mounts/preview_post.py
python aiModule/gpt6ModelingTest/test/stage5_mounts/archive_post.py
```

依赖四座体版本、异形座局部版本、相关验证记录和第四阶段参考 BREP。
