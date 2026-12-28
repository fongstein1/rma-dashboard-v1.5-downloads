from openpyxl import load_workbook
from pathlib import Path
from copy import copy
p=Path(__file__).parent
f=p/'fixtures';f.mkdir(exist_ok=True)
def make(name,mut):
 w=load_workbook(p/'sample.xlsx');mut(w);w.save(f/(name+'.xlsx'))
def change(w,s,k,value,row=2):
 ws=w[s];headers=[c.value for c in ws[1]];ws.cell(row,headers.index(k)+1,value=value) if value is not None else setattr(ws.cell(row,headers.index(k)+1),'value',None)
make('missing-tab',lambda w:w.remove(w['Commentary']))
make('renamed-tab',lambda w:setattr(w['Commentary'],'title','Notes'))
make('renamed-column',lambda w:setattr(w['Commentary']['A1'],'value','wrong'))
make('duplicate-order',lambda w:change(w,'Reserve Movements','canonical_order',1))
make('invalid-date',lambda w:change(w,'Reserve Movements','quarter_end_date','2025-04-31'))
make('invalid-number',lambda w:change(w,'Reserve Movements','opening_cents',1.01))
make('missing-key',lambda w:change(w,'Reserve Movements','record_id',None))
make('broken-product-ref',lambda w:change(w,'Product Mapping','product_name','Invalid product'))
make('bad-schema',lambda w:change(w,'Metadata','value','9.9'))
make('formula',lambda w:change(w,'Reserve Movements','opening_cents','=1+1'))
make('formula-string',lambda w:change(w,'Commentary','commentary_text','=HYPERLINK("https://example.test","x")'))
make('zero-negative-large',lambda w:change(w,'Reserve Movements','opening_cents',-999999999999999))
def comment(w):
 change(w,'Commentary','commentary_text','<img src="https://example.invalid/attack" onerror="window.__xss=1"> 漢字 café '+ 'x'*800)
 change(w,'Commentary','source_commentary_verbatim','<img src="https://example.invalid/attack" onerror="window.__xss=1"> 漢字 café '+ 'x'*800)
make('unicode-xss',comment)
make('threshold-edit',lambda w:change(w,'Reasonability Thresholds','sd_multiplier',2))
make('threshold-blank',lambda w:change(w,'Reasonability Thresholds','sd_multiplier',None))
make('mapping-ref',lambda w:change(w,'Mapping Register','target_record_id','BOGUS'))
(f/'corrupt.xlsx').write_bytes(b'PK\x03\x04foobar')
(f/'wrong-format.xlsx').write_text('not a spreadsheet')

make('deleted-table',lambda w: w['Commentary'].tables.clear())
make('renamed-table',lambda w:setattr(w['Commentary'].tables['tblCommentary'],'displayName','OtherTable'))
make('external-link',lambda w:setattr(w['Commentary']['AD2'],'hyperlink','https://example.invalid/external'))
def change_record(w,s,record_id,k,value):
 ws=w[s];hs=[c.value for c in ws[1]];idx=hs.index('record_id')
 for r in range(2,ws.max_row+1):
  if ws.cell(r,idx+1).value==record_id:
   ws.cell(r,hs.index(k)+1).value=value;return
 raise ValueError(record_id)
def revised_amount(w):
 for s,r,n in [('Reserve Movements','NEW7',1120000),('Reserve Movements','DEATH7',-300000),('Validation','REVIEW-2026-Q4-CHECK_NEW',1120000),('Validation','REVIEW-2026-Q4-CHECK_DEATH',-300000)]:
  change_record(w,s,r,'amount_cents',n)
  change_record(w,s,r,'source_reported_amount',f'{n/100:.2f}')
 change_record(w,'Commentary','COMMENT7','source_commentary_verbatim','Fictional reallocation between additions and deaths; total unchanged.')
 change_record(w,'Commentary','COMMENT7','commentary_text','Fictional reallocation between additions and deaths; total unchanged.')
make('reconciled-edit',revised_amount)
def large(w):
 for name in ['Reserve Movements','Validation']:
  ws=w[name];hs=[c.value for c in ws[1]]
  for r in range(2,ws.max_row+1):
   for field in ['opening_cents','closing_cents','amount_cents','source_reported_total_cents','expected_movement_cents']:
    c=ws.cell(r,hs.index(field)+1)
    if c.value is not None and c.value!='':c.value=str(int(c.value)*100000000)
   c=ws.cell(r,hs.index('source_reported_amount')+1)
   if c.value is not None and c.value!='':
    from decimal import Decimal
    c.value=format(Decimal(str(c.value))*100000000,'f')
make('exact-large-text',large)
make('numeric-id',lambda w:change(w,'Reserve Movements','record_id',1000))
make('numeric-original-amount',lambda w:change(w,'Reserve Movements','source_reported_amount',1000,row=3))
make('sixteen-digit-cell',lambda w:change(w,'Reserve Movements','opening_cents',1234567890123456))
