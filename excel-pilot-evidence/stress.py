from pathlib import Path
import csv,shutil,subprocess,sys,zipfile,re
p=Path(__file__).parent;tmp=p/'stress-build';tmp.mkdir(exist_ok=True)
for n in ('make-workbook.py','baseline-dictionary.md'):shutil.copy2(p/n,tmp/n)
def read(n):
 with (p/n).open(encoding='utf-8-sig',newline='') as f:
  d=csv.DictReader(f);return d.fieldnames,list(d)
def write(n,fields,data):
 with (tmp/n).open('w',encoding='utf-8',newline='') as f:
  d=csv.DictWriter(f,fieldnames=fields);d.writeheader();d.writerows(data)
fields,rows=read('baseline.csv');mf,maps=read('baseline-mapping.csv')
new=[];newm=[]
for i in range(12):
 pre=f'S{i:02d}-'
 def prefix(r,keys):
  return {k:(pre+v if v and k in keys else v) for k,v in r.items()}
 for r in rows:
  x=prefix(r,{'record_id','segment_id','product_code','source_id','source_record_key','source_row_id','source_revision_of','commentary_id','reconciliation_control_id','aggregation_group_id','source_commentary_row_id','source_commentary_excerpt_id','known_event_id'})
  if x['related_record_ids']:x['related_record_ids']='|'.join(pre+y for y in x['related_record_ids'].split('|'))
  new.append(x)
 for r in maps:
  x=prefix(r,{'mapping_id','source_id','source_record_key','source_row_id','target_segment_id','product_code','target_record_id','aggregation_group_id','control_id','source_commentary_row_id'})
  newm.append(x)
write('baseline.csv',fields,new);write('baseline-mapping.csv',mf,newm)
subprocess.run([sys.executable,str(tmp/'make-workbook.py')],check=True)
shutil.copy2(tmp/'sample.xlsx',p/'fixtures'/'stress.xlsx')
# Formula with fabricated cached value: still reject because formula flag is present.
with zipfile.ZipFile(p/'fixtures'/'formula.xlsx') as src,zipfile.ZipFile(p/'fixtures'/'stale-formula-cache.xlsx','w',zipfile.ZIP_DEFLATED) as out:
 for name in src.namelist():
  b=src.read(name)
  if name=='xl/worksheets/sheet1.xml':b=b.replace(b'<f>1+1</f><v></v>',b'<f>1+1</f><v>999</v>')
  out.writestr(name,b)
