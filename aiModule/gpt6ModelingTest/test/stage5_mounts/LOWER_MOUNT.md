# 第五阶段第三件：左下安装座

交付文件为 `B_pillar_stage5_three_mounts.FCStd`，用 `OpenThreeMounts.FCMacro` 打开。前三件分别由 `TypicalMount`、`MiddleMount`、`LowerMount` 控制，最终整件对象为 `ShellWithThreeMounts`。修改尺寸后重算即可更新融合。首件及中部件的原交付文件保留不变。

| 参数 | 左下安装座 |
| --- | --- |
| DatumX / DatumY / DatumZ | -99.687440 / -12.716769 / 48.338786 mm |
| FrontWidth / FrontHeight | 约 14.805 / 15.302 mm，由参考前板测定 |
| Wall | 2.5 mm |
| Depth | 35.184677 mm |
| RootSlopeX / RootSlopeZ | 0.140286 / -0.296416 |
| RootOverlap | 1.050347 mm，相对于拟合基准斜面 |

该件沿用已验证的钥匙孔安装座模板，前板按空间位置、平面类型和法向识别。靠壳斜面由当前工程壳体的九点射线交点拟合，模型构建不引用易变化的面编号。

已检查前板两侧材料、钥匙孔和下入口、板厚从 2.5 改为 2.8 mm 的重算、局部有效闭合单实体以及增强布尔检查。实际靠壳边界采样中，最小搭接约 0.389 mm，距壳体外表面的最小余量约 0.390 mm；这些是采样值，不代表连续边界的严格最小值。三个安装座与壳体融合的结果、保存重开结果及哈希见 `validation_lower.json`。

继续使用工程复现口径。左下安装座的靠壳深度按现有工程壳体调整，支撑壁比参考件更长；前板和孔槽仍以参考基准定位。小圆角、局部台阶和精确等厚过渡保留首件的简化方式。三视图见 `lower_mount_comparison.png`。第四阶段已知偏差继续保留，没有将本轮结果解释为全模型精确复现。

请同时保留 `MountFeature.py`、`MountUnion.py`，以便参数特征重算。当前完成三个同类安装座，异形安装座、独立加强筋及其他局部结构尚未完成，下一轮转向异形安装座。

在仓库根目录复现：

```powershell
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py build_lower_mount.py --timeout 900
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py check_lower_boundary.py --timeout 300
.pixi/envs/default/python.exe aiModule/gpt6ModelingTest/test/stage5_mounts/preview_lower.py
python aiModule/gpt6ModelingTest/test/stage5_mounts/archive_lower.py
```

依赖两个安装座版本、其验证记录，以及第四阶段参考与壳体 BREP 检查点。原有验证记录不覆盖。
