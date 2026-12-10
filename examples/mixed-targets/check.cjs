'use strict';
const fs=require('fs'),vm=require('vm'),crypto=require('crypto'),path=require('path'),assert=require('assert/strict');
const dir=__dirname,html=fs.readFileSync(path.resolve(dir,'../../free_checker.html'),'utf8'),sha=crypto.createHash('sha256').update(html).digest('hex');
assert.equal(sha,'57b554f692842ac6e0c52fd0b920ff3d8f18a8745c71c25b419bd5ca6e3566e1');
const script=[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m=>m[1]).find(s=>s.includes('function analyze('));
const core=script.slice(0,script.indexOf('const EDITION=')),ctx={URL};vm.createContext(ctx);vm.runInContext(core,ctx);
const a='https://example.com/a',b='https://example.com/b',c='https://example.com/c',d='https://example.com/d',e='https://example.com/e',bad='ftp://example.com/rejected',x='https://example.com/x',y='https://example.com/y';
const base=[[a,b],[b,c]],csv=rows=>'Source,Target,Status\n'+rows.map(([s,t])=>[s,t,301].join(',')).join('\n');
const fixtures=[
 ['rejected_only',[...base,[c,bad]],0,{INVALID_URL:1,INVALID_OUTGOING_PATH:2}],
 ['mixed_valid_then_rejected',[...base,[c,d],[c,bad]],0,{INVALID_URL:1,INVALID_OUTGOING_PATH:3}],
 ['mixed_rejected_then_valid',[...base,[c,bad],[c,d]],0,{INVALID_URL:1,INVALID_OUTGOING_PATH:3}],
 ['remove_rejected',[...base,[c,d]],1,{REDIRECT_CHAIN:2}],
 ['repair_to_same_target',[...base,[c,d],[c,d]],1,{DUPLICATE_SOURCE:1,REDIRECT_CHAIN:2}],
 ['repair_to_different_valid_target',[...base,[c,d],[c,e]],0,{CONFLICTING_SOURCE:1,AMBIGUOUS_PATH:4}],
 ['mixed_with_independent_valid_path',[...base,[c,d],[c,bad],[x,y]],1,{INVALID_URL:1,INVALID_OUTGOING_PATH:3}]
];
const results=fixtures.map(([name,rows,terminals,expected])=>{const text=csv(rows),r=ctx.analyze(text,'','',{limit:25}),counts={};r.issues.forEach(i=>counts[i.code]=(counts[i.code]||0)+1);assert.equal(r.version,'1.0.6');assert.equal(r.terminalTargets,terminals,name+' terminal count');assert.deepEqual(counts,expected,name+' findings');fs.writeFileSync(path.join(dir,name+'.csv'),text+'\n');return {name,csv:text,result:r}});
for(const name of ['mixed_valid_then_rejected','mixed_rejected_then_valid']){const r=results.find(x=>x.name===name).result;assert.deepEqual(Array.from(r.issues.filter(i=>i.code==='INVALID_OUTGOING_PATH'),i=>i.source).sort(),[a,b,c]);assert.equal(r.issues.some(i=>i.code==='REDIRECT_CHAIN'),false);assert.equal(r.issues.some(i=>i.code==='CONFLICTING_SOURCE'),false)}
const result={checked_at:new Date().toISOString(),source:{repo:'vicatnight/migration-gate-free',commit:'8dcb7759d6235de9dfc28be71116d299491c3dcf',path:'free_checker.html',blob:'6cebf33de30ec0c2574f46a049f93e7ab9e0a929',bytes:Buffer.byteLength(html),sha256:sha},method:'Extract actual deterministic core up to const EDITION from unchanged current HTML and execute in Node vm with URL; no UI stubs, source mutations, browser or network calls. Seven synthetic fixtures with exact diagnostics, terminal counts and mixed-source membership assertions.',fixtures:results,assessment:'Mixed valid+rejected source blocks all paths reaching that source, including its own otherwise-valid row, independent of row order. It does not select the valid target or infer server precedence. No false-terminal/chain-shortening defect reproduced in these fixtures.',limits:['Current public free edition source tested only; paid ZIP, live hosted body, DOM and report rendering were not rechecked.','All inputs are synthetic exact absolute URLs; no live redirects or private crawl data.','The policy cannot establish actual server rule ordering or which conflicting deployment rule wins.']};
fs.writeFileSync(path.join(dir,'results.json'),JSON.stringify(result,null,2)+'\n');console.log(JSON.stringify({source:result.source,fixtures:results.map(({name,result:r})=>({name,terminals:r.terminalTargets,validRows:r.validRows,codes:r.issues.map(i=>i.code)})),assessment:result.assessment},null,2));
