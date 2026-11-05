# 第五阶段第二件：中部安装座

交付文件：`B_pillar_stage5_two_mounts.FCStd`，通过 `OpenTwoMounts.FCMacro` 打开。此文件保留首件，增加一个中部钥匙孔式安装座；并未完成全部背面结构。

中部安装座使用原 `MountFeature.py` 模板，位置由参考前板的空间范围和几何类型识别，不依赖面编号。首件模板源码和首件交付文件保持不变。

| 参数 | 中部安装座 |
| --- | --- |
| DatumX / DatumY / DatumZ | 15.312560 / -12.716769 / 301.238786 mm |
| FrontWidth / FrontHeight | 从参考前板轮廓测定，约 14.805 / 15.302 mm |
| Wall | 2.5 mm |
| Depth | 26.365244 mm |
| RootSlopeX / RootSlopeZ | 0.364927 / -0.082533 |
| RootOverlap | 0.964899 mm（相对于拟合基准斜面） |

靠壳斜面根据壳体的九点射线交点拟合，随后沿实际靠壳轮廓加密检查。这里的壳面有曲率，`RootOverlap` 不是各处实际搭接深度。最终边界采样中，最小实际搭接约 0.338 mm，距壳体外表面的最小余量约 0.253 mm。这是有限采样结果，不是全表面最小值保证。

`TypicalMount` 控制首件，`MiddleMount` 控制中部件，`ShellWithTwoMounts` 为整件输出。修改任一安装座参数后重算，整件随之更新。新增融合对象保留对象级 Base/Tool 关联，几何运算前去除不需要的面命名历史，避免在后续融合中累积面历史；没有使用支撑面编号。请同时保留 `MountFeature.py` 和 `MountUnion.py`，以便 Python 特征重算。

检查包含局部有效闭合单实体、增强布尔检查、钥匙孔及下方入口畅通、前板两侧材料、板厚从 2.5 改为 2.8 mm 的重算、靠壳接触、整件融合以及保存重开。最终结果及来源哈希见 `validation_middle.json`，参考与重建三视图见 `middle_mount_comparison.png`。

仍采用工程复现口径：小圆角、局部台阶、孔壁拔模及精确等厚过渡继续简化；阶段 4 已知耳部偏差继续保留。下一件建议处理左下方同类安装座，再逐项处理异形安装座与独立加强筋。

复现命令（仓库根目录）：

```powershell
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py build_middle_mount.py --timeout 900
python aiModule/gpt6ModelingTest/test/stage5_mounts/run.py check_middle_boundary.py --timeout 300
.pixi/envs/default/python.exe aiModule/gpt6ModelingTest/test/stage5_mounts/preview_middle.py
python aiModule/gpt6ModelingTest/test/stage5_mounts/archive_middle.py
```

依赖首件 FCStd、首件 `validation.json` 和第四阶段的参考及壳体 BREP 检查点。旧的首件验证记录不覆盖。
