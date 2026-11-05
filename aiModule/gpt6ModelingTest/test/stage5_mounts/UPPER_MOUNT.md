# 第五阶段：第五个安装座主体（上部异形座）

运行 `OpenFiveMounts.FCMacro` 打开 `B_pillar_stage5_five_mounts.FCStd`。整件输出为 `ShellWithFiveMounts`；新增座体为 `UpperAsymmetricMount`。局部文档 `B_pillar_stage5_upper_local.FCStd` 便于单独查看和调整尺寸。

本次交付上部异形安装座主体、钥匙孔、定位柱根部接口和简化下缘开口。其前伸十字定位柱、下缘浅凸台及回转连接尚未添加，留待后续逐项处理。原四座及右下座已完成的细节保留。

参考前板与右下座参考前板相差平移 (-73, +5, +474.3) mm。前板参考顶点对平移后的原参考面的最大距离约 1e-11 mm，支持沿用同类座体模板；这项验证是参考之间的同类识别，不代表重建全表面的拟合精度。重建沿用已接受的分段轮廓和圆角简化。

| 参数 | 默认值 / 作用 |
| --- | --- |
| DatumX / DatumY / DatumZ | 61.31256 / -8.716769 / 524.938786 mm |
| Wall | 2.5 mm，板厚 |
| Depth / RootOverlap | 29.5 / 1 mm，根部中心构造长度合计 30.5 mm |
| RootSlopeX / RootSlopeZ | 0.105 / 0.055，根部倾斜平面斜率 |
| HoleRadius / HoleHeight | 4.6 / 9.2 mm |
| 其余前板尺寸 | 沿用 AsymmetricMount 模板，可在 UpperAsymmetricMount 上独立调整 |

根部采用工程平面，终止在壳体厚度内部。其全局平面约为：

`Y = 21.783231 + 0.105*(X-61.31256) + 0.055*(Z-534.138786)`

根部位置依据附近壳体的 20 条 Y 向穿透线测得。默认尺寸下，10 个根部顶点全部位于壳体材料内，座体与壳体搭接约 415.28 mm³。此做法避免直接裁切上部复杂曲面产生的自相交，不使用面编号，也不要求重算时载入参考模型。大幅修改位置或深度后需重新检查根部连接，平面参数不会自动跟随壳体变化。

局部通过有效闭合单实体、增强布尔、板厚 2.5→2.8 mm 重算、孔口材料探针和保存重开检查。整件融合、保存重开和五个安装座钥匙孔中心畅通检查见 `validation_upper.json`。上一版发现的整件默认 BREP 体积数值不稳定问题仍按 [RIGHT_RETURN.md](RIGHT_RETURN.md) 记录，本次不以整件默认体积差作精确增量验收。

`upper_mount_comparison.png` 的灰线仅为参考前板面边界，蓝线为完整重建座体；侧视与俯视不包含参考侧壁，不能据此评判完整侧壁拟合。初始显示为整件；单看座体时隐藏 `ShellWithFiveMounts` 并显示 `UpperAsymmetricMount`。

复现依赖前一版右下回转连接整件及验证记录、第四阶段壳体和参考 BREP、同目录模块：

```powershell
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py inspect_upper_root.py --timeout 180
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py build_upper_local.py --timeout 600
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py assemble_upper.py --timeout 900
.pixi/envs/default/python.exe aiModule/gpt6ModelingTest/test/stage5_mounts/preview_upper.py
python aiModule/gpt6ModelingTest/test/stage5_mounts/archive_upper.py
```

下一项为上部异形座的前伸十字定位柱。其余安装结构和独立加强筋仍待继续；第五阶段未全部完成。
