// Original project Apache-2.0. Pure spectral diagnostic.
import {readFileSync} from "node:fs";
function packet(){
 const require=(ok,msg)=>{if(!ok)throw new Error(msg)};
 const sizes=[16,32,64,128,256,512,1024],rows=[];
 for(const n of sizes){
   const x=Array.from({length:n},(_,i)=>Math.sin((i+1)*Math.PI/(2*(n+1)))**2);
   const f=x.map(v=>v*v*(3-v*v)/4);
   require(f[0]>0&&f[n-1]<.5&&f.every((v,i)=>i===0||v>f[i-1]),"positive monotone spectrum");
   const min=f[0],max=f[n-1],scale=2/(min+max),rho=(max-min)/(max+min);
   const residual=c=>Math.max(...f.map(v=>Math.abs(1-c*v)));
   const observed=residual(scale),less=residual(scale/2),more=residual(scale*2);
   require(Math.abs(observed-rho)<5e-15,"minimax endpoint formula");
   require(Math.abs((1-scale*min)+(1-scale*max))<5e-15,"endpoint equioscillation");
   require(less>observed&&more>observed,"half/double negative");
   rows.push({N:n,lambda_B_min:x[0],lambda_B_max:x[n-1],spectral_product_min:min,spectral_product_max:max,
     optimal_positive_rescaling:scale,worst_residual:observed,half_scale_residual:less,double_scale_residual:more,
     residual_improvement_from_identity:1-observed,condition_B:x[n-1]/x[0]});
 }
 return {evidence_class:"CUBIC_LCU_SPECTRAL_INVERSE_COUNTEREXAMPLE",target:"B=A/4",block:"(3B-B^3)/4",
   rows,spectral_values_checked:rows.reduce((s,r)=>s+r.N,0),endpoint_controls:rows.length*2,
   half_double_scale_adverse_controls:rows.length*2,physical_target:null,provider_jobs:0,qpu_runs:0,
   qsvt_phase_sequence:null,actual_solver_performance_claim:false};
}
const output=packet();
if(process.argv.includes("--check")){
 const expected=JSON.parse(readFileSync(new URL("../results/qgr-exp05-cubic-inverse-residual-2026-12-29.json",import.meta.url),"utf8"));
 function close(a,b){if(typeof a==="number"&&typeof b==="number")return Math.abs(a-b)<=1e-13*Math.max(1,Math.abs(a),Math.abs(b));if(Array.isArray(a)&&Array.isArray(b))return a.length===b.length&&a.every((v,i)=>close(v,b[i]));if(a&&b&&typeof a==="object"&&typeof b==="object")return Object.keys(a).length===Object.keys(b).length&&Object.keys(a).every(k=>k in b&&close(a[k],b[k]));return a===b}
 if(!close(output,expected))throw new Error("spectral record mismatch");console.log("Spectral record matches");
}else console.log(JSON.stringify(output,null,2));
