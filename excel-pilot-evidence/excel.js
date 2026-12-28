const WORKBOOK_SPEC=__WORKBOOK_SPEC__;
let workbookThresholds=[{context_key:'*',driver_code:'*',sd_multiplier:1,min_observations:4,review_reason:'Baseline'}];
const defaultThreshold=()=>[{context_key:'*',driver_code:'*',sd_multiplier:1,min_observations:4,review_reason:'Baseline'}];
function thresholdFor(c,d){return workbookThresholds.find(x=>x.context_key===c&&x.driver_code===d)||workbookThresholds.find(x=>x.context_key===c&&x.driver_code==='*')||workbookThresholds.find(x=>x.context_key==='*'&&x.driver_code===d)||workbookThresholds.find(x=>x.context_key==='*'&&x.driver_code==='*')}
function checkThresholds(items,rows){
 if(!Array.isArray(items)||items.length>500)throw Error('Invalid thresholds');
 const keys=new Set(),contexts=new Set(rows.map(context)),drivers=new Set(rows.filter(r=>r.record_type==='MOVEMENT').map(r=>r.driver_code));drivers.add('ALL');
 for(const x of items){if(typeof x.context_key!=='string'||typeof x.driver_code!=='string'||(x.context_key!=='*'&&!contexts.has(x.context_key))||(x.driver_code!=='*'&&!drivers.has(x.driver_code))||!Number.isFinite(x.sd_multiplier)||x.sd_multiplier<0.1||x.sd_multiplier>10||!Number.isInteger(x.min_observations)||x.min_observations<4||x.min_observations>7||typeof x.review_reason!=='string'||!x.review_reason.trim())throw Error('Invalid reasonability threshold or scope');const key=JSON.stringify([x.context_key,x.driver_code]);if(keys.has(key))throw Error('Duplicate threshold scope');keys.add(key)}
 if(!keys.has('["*","*"]'))throw Error('Default threshold required');return items;
}
function parseWorkbook(bytes){
 if(bytes.byteLength<4||bytes.byteLength>15*1024*1024)throw Error('Workbook size must be 4 bytes to 15 MB');
 const u=new Uint8Array(bytes);if(u[0]!==80||u[1]!==75||u[2]!==3||u[3]!==4)throw Error('Not an XLSX ZIP workbook');
 // Bound expanded ZIP size before giving it to the parser; reject encrypted and ZIP64 containers.
 const view=new DataView(bytes);let end=-1;
 for(let i=u.length-22;i>=Math.max(0,u.length-65557);i--){if(view.getUint32(i,true)===0x06054b50&&i+22+view.getUint16(i+20,true)===u.length){end=i;break}}
 if(end<0)throw Error('Invalid ZIP directory');
 const entries=view.getUint16(end+10,true),size=view.getUint32(end+12,true),start=view.getUint32(end+16,true);
 if(view.getUint16(end+4,true)||view.getUint16(end+6,true)||entries>2000||view.getUint16(end+8,true)!==entries||start+size!==end)throw Error('Unsupported ZIP directory');
 let pos=start,total=0;
 for(let i=0;i<entries;i++){if(pos+46>end||view.getUint32(pos,true)!==0x02014b50)throw Error('Invalid ZIP entry');const flags=view.getUint16(pos+8,true),compressed=view.getUint32(pos+20,true),expanded=view.getUint32(pos+24,true),offset=view.getUint32(pos+42,true);if(flags&1||compressed===0xffffffff||expanded===0xffffffff||offset>=start)throw Error('Unsupported ZIP entry');total+=expanded;if(total>80*1024*1024)throw Error('Workbook expands beyond 80 MB');pos+=46+view.getUint16(pos+28,true)+view.getUint16(pos+30,true)+view.getUint16(pos+32,true)}
 if(pos!==end)throw Error('Invalid ZIP directory length');
 const book=XLSX.read(bytes,{type:'array',cellFormula:true,cellDates:false,bookVBA:true,bookFiles:true,cellHTML:false,cellStyles:false,sheetStubs:true});
 if(book.vbaraw)throw Error('Macro-enabled workbook is not supported');
 const S=WORKBOOK_SPEC;
 if(book.SheetNames.length!==S.tabs.length||S.tabs.some(n=>!book.SheetNames.includes(n)))throw Error('Missing, renamed or unexpected tabs; expected '+S.tabs.join(', '));
 // Verify actual OOXML relationships and named table bounds, not merely visible worksheet cells.
 const relationNS='http://schemas.openxmlformats.org/officeDocument/2006/relationships';
 const xml=path=>{const f=book.files?.[path];if(!f?.content)throw Error('Missing workbook component '+path);const raw=new TextDecoder('utf-8',{fatal:true}).decode(f.content);if(/<!DOCTYPE|<!ENTITY/i.test(raw))throw Error('DTD/entity declarations forbidden');const doc=new DOMParser().parseFromString(raw,'application/xml');if(doc.getElementsByTagName('parsererror').length)throw Error('Invalid OOXML component '+path);return doc};
 const elems=(doc,name)=>Array.from(doc.getElementsByTagNameNS('*',name));
 const relPath=path=>path.slice(0,path.lastIndexOf('/')+1)+'_rels/'+path.slice(path.lastIndexOf('/')+1)+'.rels';
 const resolvePart=(base,target)=>{if(!target||/[\\?#:%]/.test(target))throw Error('Invalid relationship target');const result=target.startsWith('/')?[]:base.split('/').slice(0,-1);for(const segment of target.split('/')){if(!segment||segment==='.')continue;if(segment==='..'){if(!result.length)throw Error('Invalid relationship traversal');result.pop()}else result.push(segment)}return result.join('/')};
 const relationships=path=>elems(xml(relPath(path)),'Relationship');
 for(const key of book.keys||[]){if(/externalLinks|vbaProject/i.test(key))throw Error('External links or macros forbidden');if(key.endsWith('.rels'))for(const r of elems(xml(key),'Relationship'))if(r.getAttribute('TargetMode')==='External')throw Error('External relationship forbidden')}
 const wbXML=xml('xl/workbook.xml'),wbRels=relationships('xl/workbook.xml'),tableInfo=new Map();
 for(const sheet of elems(wbXML,'sheet')){
   const n=sheet.getAttribute('name'),rid=sheet.getAttributeNS(relationNS,'id'),rel=wbRels.find(r=>r.getAttribute('Id')===rid&&r.getAttribute('Type').endsWith('/worksheet'));
   if(!rel||tableInfo.has(n))throw Error('Invalid sheet relationship '+n);
   const sheetPath=resolvePart('xl/workbook.xml',rel.getAttribute('Target')),sheetDoc=xml(sheetPath),parts=elems(sheetDoc,'tablePart');
   if(parts.length!==1)throw Error('Exactly one named table required in '+n);
   const tableRid=parts[0].getAttributeNS(relationNS,'id'),tableRel=relationships(sheetPath).find(r=>r.getAttribute('Id')===tableRid&&r.getAttribute('Type').endsWith('/table'));
   if(!tableRel)throw Error('Missing named-table relationship in '+n);
   const t=xml(resolvePart(sheetPath,tableRel.getAttribute('Target'))).documentElement;
   const expected='tbl'+n.replace(/[^A-Za-z0-9]/g,'');
   if(t.localName!=='table'||t.getAttribute('name')!==expected||t.getAttribute('displayName')!==expected||t.getAttribute('totalsRowCount')==='1'||t.getAttribute('headerRowCount')==='0'||elems(t,'calculatedColumnFormula').length||elems(t,'totalsRowFormula').length)throw Error('Invalid named table '+expected);
   tableInfo.set(n,{ref:t.getAttribute('ref'),headers:elems(t,'tableColumn').map(c=>c.getAttribute('name'))});
 }
 if(tableInfo.size!==S.tabs.length)throw Error('Invalid named-table inventory');
 function table(name,headers,numeric=[]){
  const ws=book.Sheets[name];if(!ws||!ws['!ref'])throw Error('Empty tab '+name);
  if(ws['!merges']?.length)throw Error('Merged cells forbidden: '+name);
  const meta=tableInfo.get(name);if(!meta||meta.ref!==ws['!ref']||JSON.stringify(meta.headers)!==JSON.stringify(headers))throw Error('Named table ref/header mismatch in '+name);const range=XLSX.utils.decode_range(ws['!ref']);if(range.s.r!==0||range.s.c!==0||range.e.c+1!==headers.length||range.e.r>15000)throw Error('Invalid table extent in '+name);
  for(const [address,c] of Object.entries(ws)){if(address.startsWith('!'))continue;if(c.f||c.F||c.t==='e')throw Error('Formula or Excel error forbidden: '+name+'!'+address)}
  for(let c=0;c<headers.length;c++){const cell=ws[XLSX.utils.encode_cell({r:0,c})];if(cell?.v!==headers[c])throw Error('Missing, renamed, duplicate or reordered header '+headers[c]+' in '+name)}
  const out=[];
  for(let r=1;r<=range.e.r;r++){
   const row={};let present=false;
   for(let c=0;c<headers.length;c++){const k=headers[c],cell=ws[XLSX.utils.encode_cell({r,c})],v=cell?.v;let s='';
    if(v!==undefined&&v!==null&&v!==''){present=true;if(cell.t==='n'){if(!numeric.includes(k)||!Number.isFinite(v)||(k!=='sd_multiplier'&&(!Number.isSafeInteger(v)||Math.abs(v)>=1e15)))throw Error('Invalid number '+name+' row '+(r+1)+' '+k);s=String(v)}
     else if(cell.t==='b'){if(!['is_additive','basis_change_flag','methodology_change_flag','population_change_flag','benchmark_eligible','current_cause_verified'].includes(k))throw Error('Boolean forbidden in text field '+k);s=v?'true':'false'}else if(cell.t==='s'||cell.t==='str'){s=String(v)}else throw Error('Unsupported cell type '+name+' row '+(r+1)+' '+k);
     if(s.length>32767)throw Error('Cell text exceeds Excel maximum');
    }
    row[k]=s;
   }
   if(!present)throw Error('Blank row inside '+name+' row '+(r+1));out.push(row);
  }
  if(!out.length)throw Error('Empty table '+name);return out;
 }
 const metaRows=table('Metadata',['key','value']);if(metaRows.length!==5)throw Error('Metadata must contain five unique keys');const meta=Object.fromEntries(metaRows.map(x=>[x.key,x.value]));
 if(Object.keys(meta).length!==5||meta.workbook_schema_version!=='1.0'||meta.canonical_schema_version!=='1.5'||!/^[0-9]{4}-Q[1-4]$/.test(meta.reporting_quarter)||!/^[0-9]{4}-[0-9]{2}-[0-9]{2}$/.test(meta.preparation_date)||!meta.source?.trim()||!Number.isFinite(Date.parse(meta.preparation_date))||new Date(meta.preparation_date).toISOString().slice(0,10)!==meta.preparation_date)throw Error('Invalid metadata/schema version');
 const combined=[];
 for(const [name,spec] of Object.entries(S.groups)){for(const row of table(name,spec.headers,['canonical_order',...S.money])){if(!spec.types.includes(row.record_type))throw Error('Wrong record type in '+name);if(!/^[1-9][0-9]*$/.test(row.canonical_order))throw Error('Invalid canonical_order');for(const k of S.money)if(row[k]&&!/^-?[0-9]+$/.test(row[k]))throw Error('Invalid integer cents '+k);combined.push(row)}}
 if(combined.length>15000)throw Error('Too many canonical rows');
 combined.sort((a,b)=>Number(a.canonical_order)-Number(b.canonical_order));
 if(combined.some((r,i)=>Number(r.canonical_order)!==i+1))throw Error('Duplicate or missing canonical_order');
 const canonical={headers:S.fields,rows:combined.map(({canonical_order,...r})=>r)};
 if(meta.reporting_quarter!==canonical.rows.map(r=>r.fiscal_quarter).sort().at(-1))throw Error('Reporting quarter does not match latest data');
 const products=table('Product Mapping',['context_key',...S.context,'product_name']),productMap=new Map();
 for(const r of products){if(productMap.has(r.context_key)||r.context_key!==context(r)||!r.product_name.trim())throw Error('Duplicate/invalid product mapping');productMap.set(r.context_key,r.product_name)}
 if(canonical.rows.some(r=>!productMap.has(context(r))||productMap.get(context(r))!==r.product_name)||[...productMap.keys()].some(k=>!canonical.rows.some(r=>context(r)===k)))throw Error('Broken product mapping reference');
 const dict=table('Data Dictionary',['field','type','definition','input_rule']);const dkeys=new Set(dict.map(x=>x.field));if(dkeys.size!==dict.length||S.fields.some(k=>!dkeys.has(k)))throw Error('Invalid data dictionary');
 const thresholds=checkThresholds(table('Reasonability Thresholds',['context_key','driver_code','sd_multiplier','min_observations','review_reason'],['sd_multiplier','min_observations']).map(x=>({...x,sd_multiplier:Number(x.sd_multiplier),min_observations:Number(x.min_observations)})),canonical.rows);
 const mapping=csv({headers:S.mapping,rows:table('Mapping Register',S.mapping)});
 const found=validate(canonical);if(found.some(x=>x.severity==='Error'))throw Error(found.filter(x=>x.severity==='Error').slice(0,3).map(x=>x.code+': '+x.description).join('; '));
 const check=mappingConsistency(canonical,mapping);if(!check.status.startsWith('PASS'))throw Error('Mapping register '+check.status+': '+check.findings.slice(0,3).join('; '));
 return {canonical,mapping,thresholds};
}
$('workbook').onchange=async e=>{
 const file=e.target.files[0];if(!file)return;const priorData=data;
 try{if(!/\.xlsx$/i.test(file.name))throw Error('Choose an .xlsx file');if(file.size>15*1024*1024)throw Error('Workbook too large');const parsed=parseWorkbook(await file.arrayBuffer());if(data!==priorData)throw Error('Dataset changed while reading workbook; retry');if(load(csv(parsed.canonical),false)){workbookThresholds=parsed.thresholds;mappingText=parsed.mapping;render();$('message').textContent='Excel imported '+data.rows.length+' canonical records and local mapping register. Source-byte verification remains pending.'}}catch(err){$('message').textContent='Excel import rejected: '+err.message+' Previous data retained.'}finally{e.target.value=''}
};

