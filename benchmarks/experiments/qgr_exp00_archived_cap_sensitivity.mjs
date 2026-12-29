// Original project Apache-2.0. Static cost proxy reanalysis, not hardware.
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
function packet(sdk, grid) {
  const require=(ok,message)=>{if(!ok)throw new Error(message)};
  const byId=new Map(grid.cases.map(x=>[x.id,x]));
  require(sdk.rows.length===7&&byId.size===7,"seven cases");
  const offsets=[0,7,16,23], weights=[1,5,10], factors=[[1,2],[1,1],[2,1],[4,1]];
  function replay(evals,costs,cap,order){
    let used=0, seen=[];
    for(const i of order){if(used+costs[i]>cap)break;used+=costs[i];seen.push(i)}
    require(used<=cap&&(seen.length===32||used+costs[order[seen.length]]>cap),"strict prefix");
    return {evaluations:seen.length,used,best_accepted:seen.length?Math.max(...seen.map(i=>evals[i].accepted)):null};
  }
  function outcome(a,b){return b.best_accepted===null?"star-no-evaluation":a.best_accepted===null?"ordinary-no-evaluation":b.best_accepted>a.best_accepted?"star-higher":"ordinary-higher-or-tie"}
  const results=[];let verified=0;
  for(const row of sdk.rows){
    const g=byId.get(row.id);require(g&&g.split===row.split&&row.split!=="test","identity/split");
    const e=[g.ordinary_evaluations,g.star_evaluations],counts=row.per_angle_counts_interleaved_ordinary_star;
    require(counts.length===64&&e.every(x=>x.length===32),"grid size");
    for(const w of weights){
      const costs=[0,1].map(j=>Array.from({length:32},(_,i)=>{let c=counts[2*i+j];require(c.length===3&&c.every(Number.isSafeInteger)&&c.every(v=>v>=0),"actual resource count");return c[0]+w*c[1]}));
      const cap=Math.min(...costs.map(a=>a.reduce((s,v)=>s+v,0)));
      for(const offset of offsets){
        const order=Array.from({length:32},(_,i)=>(13*i+offset)%32);
        require(new Set(order).size===32,"unique prefix order");
        const baseline=row.comparisons.find(x=>x.cz_weight===w&&x.offset===offset);
        const ordinary=replay(e[0],costs[0],cap,order),star=replay(e[1],costs[1],cap,order);
        require(baseline.cap===cap&&JSON.stringify(baseline.ordinary)===JSON.stringify(ordinary)&&JSON.stringify(baseline.star)===JSON.stringify(star)&&baseline.outcome===outcome(ordinary,star),"replay binding");verified++;
        const variants=factors.map(([a,b])=>{let budget=Math.floor(cap*a/b),o=replay(e[0],costs[0],budget,order),s=replay(e[1],costs[1],budget,order);return {factor:a+"/"+b,cap:budget,ordinary:o,star:s,outcome:outcome(o,s)}});
        const firstBoth=Math.max(costs[0][order[0]],costs[1][order[0]]);
        const bestBudget=costs.map((c,j)=>{let best=Math.max(...e[j].map(a=>a.accepted)),used=0;for(const i of order){used+=c[i];if(e[j][i].accepted===best)return used}throw new Error("no best")});
        require(replay(e[0],costs[0],firstBoth,order).evaluations>0&&replay(e[1],costs[1],firstBoth,order).evaluations>0,"first common cap");
        require(replay(e[0],costs[0],firstBoth-1,order).evaluations===0||replay(e[1],costs[1],firstBoth-1,order).evaluations===0,"one below common cap");
        results.push({id:row.id,weight:w,offset,first_common_eval_cap:firstBoth,first_best_cap_ordinary:bestBudget[0],first_best_cap_star:bestBudget[1],variants});
      }
    }
  }
  const summaries=weights.flatMap(weight=>factors.map(([a,b])=>{let factor=a+"/"+b,rs=results.filter(x=>x.weight===weight).map(x=>x.variants.find(v=>v.factor===factor)),counts={};for(const v of rs)counts[v.outcome]=(counts[v.outcome]||0)+1;return {weight,factor,outcomes:counts,star_evaluation_range:[Math.min(...rs.map(v=>v.star.evaluations)),Math.max(...rs.map(v=>v.star.evaluations))]}}));
  return {evidence_class:"ARCHIVED_STATIC_CZ_CAP_SENSITIVITY_REANALYSIS",source_baseline_replays_verified:verified,threshold_boundary_checks:results.length*2,variant_comparisons:results.length*4,summaries,rows:results,test_split_touched:false,provider_jobs:0,qpu_runs:0,native_cost_claim:false};
}
const read=name=>readFileSync(new URL("../results/"+name,import.meta.url),"utf8");
const sdk=JSON.parse(read("qgr-exp00-archived-cz-grid-proxy-2026-12-29.json"));
const raw=read("qgr-exp00-matched-ideal-grid-2026-12-29.json");
if(createHash("sha256").update(raw).digest("hex")!==sdk.grid_sha256)throw new Error("grid digest mismatch");
const output=packet(sdk,JSON.parse(raw));
if(process.argv.includes("--check")){
  if(JSON.stringify(output)!==JSON.stringify(JSON.parse(read("qgr-exp00-archived-cap-sensitivity-2026-12-29.json"))))throw new Error("record mismatch");
  console.log("Archive cap sensitivity record matches");
}else console.log(JSON.stringify(output,null,2));
