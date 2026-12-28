from pathlib import Path
import json
p=Path(__file__).parent
html=(p/'baseline.html').read_text(encoding='utf-8')
js=(p/'excel.js').read_text(encoding='utf-8').replace('__WORKBOOK_SPEC__',(p/'spec.json').read_text(encoding='utf-8'))
lib=(p/'xlsx.full.min.js').read_text(encoding='utf-8')
license=(p/'LICENSE-sheetjs.txt').read_text(encoding='utf-8').replace('-->','-- >')
assert '</script' not in lib.lower()
html=html.replace('<title>','<!-- SheetJS CE 0.20.3; Apache License 2.0; SHA-256 CC015130AA8521E7F088F88898EBA949CCDCBFB38DF0BD129B44B7273C3A6F41\n'+license+'\n--><title>',1)
html=html.replace('v1.5.1 controlled synthetic test build','v1.5.2 Excel workbook pilot (based on v1.5.1)',1)
html=html.replace('<label>Load canonical CSV','<label>Load Excel workbook <input type="file" id="workbook" accept=".xlsx,application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"></label><label>Load canonical CSV',1)
# Initialize settings before user events. Reset settings only on successful CSV replacement.
html=html.replace('data=next;decisions=nextDecisions;if(!append){','data=next;decisions=nextDecisions;if(!append){workbookThresholds=defaultThreshold();',1)
html=html.replace('let bm=benchmark(values);chart(points,bm);','let rule=thresholdFor(ctx,driver);let bm=values.length>=rule.min_observations?benchmark(values):null;chart(points,bm?{...bm,sd:bm.sd*rule.sd_multiplier}:null);',1)
html=html.replace('Green band: prior mean – 1 sample SD.','Green band: prior mean ± configured sample SD multiplier.').replace('Green band: prior mean ± 1 sample SD.','Green band: prior mean ± configured sample SD multiplier.')
html=html.replace('A band breach prompts investigation; it is not a conclusion.',"Band: ±${rule.sd_multiplier} SD. A band breach prompts investigation; it is not a conclusion.",1)
html=html.replace('Band unavailable: at least four eligible prior observations required.','Band unavailable: configured minimum eligible prior observations required.',1)
# Persist threshold policy in existing audit session JSON (old sessions remain compatible).
html=html.replace('schema:\'RMA-session-1\',exported_at:',"schema:'RMA-session-1',workbook_thresholds:workbookThresholds,thresholds_sha256:await digest(JSON.stringify(workbookThresholds)),exported_at:",1)
html=html.replace('const parsed=parseCSV(v.csv);if(v.rows','const parsed=parseCSV(v.csv);let restoredThresholds=defaultThreshold();if(v.workbook_thresholds){if(await digest(JSON.stringify(v.workbook_thresholds))!==v.thresholds_sha256)throw Error("Threshold digest mismatch");restoredThresholds=checkThresholds(v.workbook_thresholds,parsed.rows)}if(v.rows',1)
html=html.replace("mappingText=v.mapping_csv||'';recordedSourceChecks=history;showSourceReview();","mappingText=v.mapping_csv||'';recordedSourceChecks=history;workbookThresholds=restoredThresholds;render();showSourceReview();",1)
html=html.replace('</script></body></html>','\n'+js+'\n</script></body></html>',1)
html=html.replace('<script>','<script>'+lib+'</script><script>',1)
(p/'dashboard.html').write_text(html,encoding='utf-8')
