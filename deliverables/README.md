# 参数化模型交付

Git 中的大文件按 32 MiB 分块保存。克隆仓库后，在仓库根目录运行：

```powershell
python deliverables/large_files/restore.py
```

脚本校验各分块及完整文件 SHA256，恢复默认 FCStd 和最终 ZIP，不覆盖内容已改变的同名文件。无需 Git LFS。

恢复后查看 `B_pillar_parametric/START_HERE.md`，运行其中的 `OpenParameters.FCMacro`；或分发 `B_pillar_parametric_2026-11-05.zip`。本目录保存最终默认参数交付，历史建模过程中按既有 .gitignore 排除的中间 FCStd、缓存和工作日志不属于此交付包。
