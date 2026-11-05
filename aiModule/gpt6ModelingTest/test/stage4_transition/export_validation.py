"""Archive topology checks and report reference-fit acceptance separately."""
import hashlib,json,shutil,subprocess,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
WORK=HERE/'work'
TEST=HERE.parent

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    path=WORK/'rebuild_manifest.json';manifest=json.loads(path.read_text(encoding='utf-8'))
    if manifest.get('status')!='passed':raise RuntimeError('The current rebuild has not passed')
    model=HERE/'B_pillar_stage4_transition.FCStd'
    if sha(model)!=manifest['output_sha256']:raise RuntimeError('Candidate changed after validation')
    for item in manifest['inputs']:
        if sha(TEST/item['path'])!=item['sha256']:raise RuntimeError('An input changed: '+item['path'])
    for name,digest in manifest['scripts'].items():
        if sha(HERE/name)!=digest:raise RuntimeError('A recorded script changed: '+name)
    for task in manifest['tasks']:
        if sha(WORK/(task['task']+'.json'))!=task['result_sha256']:raise RuntimeError('A validation result changed: '+task['task'])
    face_path=WORK/'audit_preserved_faces.json'
    face_audit=json.loads(face_path.read_text()) if face_path.exists() else {}
    if face_audit.get('candidate_sha256')!=sha(WORK/'integrated_candidate.brep') or face_audit.get('source_sha256')!=sha(WORK/'split_full_source.brep') or face_audit.get('script_sha256')!=sha(HERE/'audit_preserved_faces.py'):
        subprocess.run([sys.executable,str(HERE/'run.py'),'audit_preserved_faces.py','--timeout','300'],check=True)
        face_audit=json.loads(face_path.read_text())
    if not face_audit.get('passed'):raise RuntimeError('The outside-face preservation audit failed')
    root_path=WORK/'audit_root_fillets.json'
    root_audit=json.loads(root_path.read_text()) if root_path.exists() else {}
    if not isinstance(root_audit,dict) or root_audit.get('candidate_sha256')!=sha(WORK/'integrated_candidate.brep') or root_audit.get('script_sha256')!=sha(HERE/'audit_root_fillets.py'):
        subprocess.run([sys.executable,str(HERE/'run.py'),'audit_root_fillets.py','--timeout','300'],check=True)
        root_audit=json.loads(root_path.read_text())
    root_failures=[w for w in root_audit['witnesses'] if w['reference_inside'] and not w['candidate_inside']]
    review=dict(status='passed' if root_audit.get('passed') else 'needs_root_fillet_repair',
                topology_checks_passed=True,reference_root_fit_passed=bool(root_audit.get('passed')),
                model_sha256=sha(model),root_witness_count=len(root_audit['witnesses']),root_witness_failures=len(root_failures))
    output=HERE/'validation';output.mkdir(exist_ok=True)
    for name in ['rebuild_manifest']+[x['task'] for x in manifest['tasks']]:shutil.copy2(WORK/(name+'.json'),output/(name+'.json'))
    shutil.copy2(face_path,output/face_path.name)
    shutil.copy2(root_path,output/root_path.name)
    (output/'review_status.json').write_text(json.dumps(review,indent=2),encoding='utf-8')
    (output/'archive_manifest.json').write_text(json.dumps(dict(model_sha256=sha(model),
        archive_script_sha256=sha(Path(__file__)),face_audit_sha256=sha(face_path),
        reports={p.name:sha(p) for p in output.glob('*.json') if p.name!='archive_manifest.json'}),indent=2),encoding='utf-8')
    whole=json.loads((WORK/'integrate_trial.json').read_text())['final']
    local=json.loads((WORK/'verify_local_web.json').read_text())
    audit=json.loads((WORK/'verify_candidate.json').read_text())
    retained=[w for side in local['sides'] for w in side['web'] if w.get('retained_stage3_fit')]
    witnesses=[w for side in local['sides'] for w in side['web']]
    anchors=[w for w in witnesses if w['strict_anchor']]
    revision=subprocess.check_output(['git','rev-parse','--short','HEAD'],cwd=HERE,text=True).strip()
    status='通过当前几何候选检查' if not root_failures else '拓扑/闭合检查通过；耳根圆角拟合未通过，第四阶段尚未最终验收'
    root_note='耳根补充见证点全部覆盖。' if not root_failures else f"耳根补充检查 {len(root_audit['witnesses'])} 个参考实体内部点，其中 {len(root_failures)} 个落在候选体外，距候选体约 {min(w['candidate_distance'] for w in root_failures):.2f}～{max(w['candidate_distance'] for w in root_failures):.2f} mm。主要位于主侧壁/耳板侧壁与端板连接处。需要补齐圆角过渡体积并重新验收；当前文件仅作为闭合候选。"
    summary=f'''# 耳部过渡修复验收

状态：**{status}**。输入基线 Git `{revision}`；运行清单见 [rebuild_manifest.json](validation/rebuild_manifest.json)。该清单的 passed 表示当时闭合及采样门禁通过，当前阶段状态以 [review_status.json](validation/review_status.json) 为准。

{root_note}

## 结果

- 整件：{whole['solids']} 个实体，{whole['faces']} 个面；有效、闭合、BOP 增强检查通过；保存后重新打开并重算检查通过。
- 左右主侧壁、耳板侧壁和带孔端板作为六个独立构件保留，分别通过增强检查；右侧连接补体另列。
- 主要材料见证点：{sum(w['inside'] for w in anchors)}/{len(anchors)} 覆盖。
- 加密材料见证点：{sum(w['inside'] for w in witnesses)}/{len(witnesses)} 直接覆盖；{len(retained)} 个点保持阶段 3 原有拟合偏差，候选与基线最近距离一致，未放大。
- 两侧矩形孔残留实体体积均为 0；检查截面中全部交线计入，形成一个外轮廓及一个矩形孔，无额外闭环。
- 区外保留曲面 {len(audit['preserved_surface_samples'])} 个采样点的最大距离为 {audit['preserved_surface_max_distance']:.8g} mm；{len(audit['material_witnesses'])} 个原材料中点均保留。
- Z40～55 mm 以外的 {len(face_audit['outside_faces'])} 个原有面均找到相同的曲面表达及匹配面积，拓扑修复未替换这些曲面。
- 输入文档、原始外内曲面及阶段 3 驱动脚本的校验和在运行前后保持一致。

## 修复范围与方法

局部验收范围 Z40～55 mm。主要替换区间：左侧 Z40～44.9 mm、右侧 Z40～47.5 mm。按参考件分别识别主侧壁、耳板侧壁和横向端板，将错误连接拆开后重新闭合。左侧以 0.02 mm 精度合并短边；右侧补齐端板前缘连接体积，并拆分不连续交线。整件接回后重新执行全部检查。

保留的三个拟合偏差位于左侧 Z44.84、Y4 mm，X 为 −208、−212、−216 mm；距离分别为 {', '.join(f"{w['candidate_distance']:.6f}" for w in retained)} mm。这些点在修复前也不位于拟合实体内部，不作为新修复缺料。

## 使用与限制

用 [OpenTransition.FCMacro](OpenTransition.FCMacro) 打开 [B_pillar_stage4_transition.FCStd](B_pillar_stage4_transition.FCStd)。宏会验证文件 SHA-256 与本次清单一致。

本交付是名义 2.5 mm 的几何快照，整件尚未联动截面或壁厚参数。右侧补体采用参考过渡面沿 −Z 扫掠后局部裁切，扫掠长度不等于曲面法向厚度。有限采样用于检验本轮修复及区外保留情况，不等于完整公差认证。

高阶曲面的解析体积对分面方式敏感，不以体积数值相等作为验收标准。直接 `Part.Wire` 组装求交边可能丢边，截面检查采用全部边的连接图及 0.00001 mm 端点连接容差。普通三角化并非本轮验收对象，未交付可打印网格。

## 复现

```powershell
python aiModule/gpt6ModelingTest/test/stage4_transition/rebuild.py
python aiModule/gpt6ModelingTest/test/stage4_transition/export_validation.py
```

模型 SHA-256：`{manifest['output_sha256']}`
'''
    (HERE/'RESULT.md').write_text(summary,encoding='utf-8')
    print('Archived validation ('+review['status']+'): '+str(output))
    return 0

if __name__=='__main__':sys.exit(main())
