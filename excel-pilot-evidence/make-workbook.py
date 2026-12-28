from pathlib import Path
import csv,json,re,datetime,collections
from openpyxl import Workbook
from openpyxl.worksheet.table import Table,TableStyleInfo
from openpyxl.styles import Font,PatternFill
from openpyxl.utils import get_column_letter
p=Path(__file__).parent
def read(name):
 with (p/name).open(encoding='utf-8-sig',newline='') as f:
  d=csv.DictReader(f); return list(d.fieldnames),list(d)
fields,rows=read('baseline.csv'); mapfields,maps=read('baseline-mapping.csv')
groups={'Reserve Movements':['BALANCE','MOVEMENT'],'Commentary':['COMMENTARY'],'Validation':['CONTROL','EVENT'],'Source Register':['SOURCE']}
context_fields=['segment_id','product_code','statutory_company','jurisdiction','regulatory_basis','reserve_measure','reserve_perspective','treaty_id','source_currency']
common=['record_id','record_type','schema_version','fiscal_quarter','quarter_end_date','product_name']+context_fields
schema={}
wb=Workbook(); wb.remove(wb.active)
def sheet(name,headers,values):
 ws=wb.create_sheet(name); ws.append(headers)
 for row in values: ws.append(row)
 assert ws.max_row>1
 tab=Table(displayName='tbl'+re.sub(r'[^A-Za-z0-9]','',name),ref=f'A1:{get_column_letter(len(headers))}{ws.max_row}')
 tab.tableStyleInfo=TableStyleInfo(name='TableStyleMedium2',showFirstColumn=False,showLastColumn=False,showRowStripes=True,showColumnStripes=False);ws.add_table(tab)
 ws.freeze_panes='B2';ws.sheet_view.showGridLines=False
 for j,k in enumerate(headers,1):
  ws.column_dimensions[get_column_letter(j)].width=min(48,max(15,len(k)+2))
 return ws
money={'opening_cents','closing_cents','amount_cents','source_reported_total_cents','expected_movement_cents'}
for name,types in groups.items():
 entries=[(i+1,r) for i,r in enumerate(rows) if r['record_type'] in types]
 # All canonical optional fields remain available, with currently unused ones hidden.
 hs=['canonical_order']+fields
 schema[name]={'headers':hs,'types':types}
 ws=sheet(name,hs,[[i]+[int(r[k]) if k in money and r[k] else r[k] or None for k in fields] for i,r in entries])
 for j,k in enumerate(hs,1):
  if k not in common and k!='canonical_order' and not any(r.get(k) for _,r in entries):ws.column_dimensions[get_column_letter(j)].hidden=True
  if k not in money and k!='canonical_order':
   for cell in ws.iter_cols(min_col=j,max_col=j,min_row=2): 
    for c in cell:c.number_format='@'
keys={}
for r in rows:
 key='|'.join(r[x] for x in context_fields)
 keys[key]=[r[x] for x in context_fields]+[r['product_name']]
sheet('Product Mapping',['context_key']+context_fields+['product_name'],[[k]+v for k,v in keys.items()])
sheet('Reasonability Thresholds',['context_key','driver_code','sd_multiplier','min_observations','review_reason'],[['*','*',1,4,'Baseline prior comparable sample standard deviation']])
sheet('Mapping Register',mapfields,[[r[k] or None for k in mapfields] for r in maps])
sheet('Metadata',['key','value'],[['workbook_schema_version','1.0'],['canonical_schema_version','1.5'],['reporting_quarter',max(r['fiscal_quarter'] for r in rows)],['source','Synthetic demonstration only'],['preparation_date','2026-12-28']])
defs=dict(re.findall(r'\| `([^\x60]+)` \| ([^\n|]+) \|',(p/'baseline-dictionary.md').read_text(encoding='utf-8')))
sheet('Data Dictionary',['field','type','definition','input_rule'],[[k,'integer cents' if k in money else 'text',defs.get(k,'Canonical field; preserve the existing meaning.'),'Literal cells only; blank means missing. No formulas.'] for k in fields]+[['canonical_order','positive integer','Stable order of canonical rows','Unique contiguous 1..N'],['context_key','text','Pipe-separated canonical reporting context','Exact match; * only in thresholds'],['sd_multiplier','number','Sample SD multiplier','0.1 to 10'],['min_observations','integer','Minimum eligible prior quarters','4 to 7']])
# Make input tabs first. Spreadsheet authoring should not need formula recalculation.
wb.active=0;wb.save(p/'sample.xlsx')
spec={'groups':schema,'fields':fields,'mapping':mapfields,'context':context_fields,'money':sorted(money),'tabs':wb.sheetnames}
(p/'spec.json').write_text(json.dumps(spec),encoding='utf-8')
