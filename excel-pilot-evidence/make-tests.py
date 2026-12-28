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
