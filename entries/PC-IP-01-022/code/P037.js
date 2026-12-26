"use strict"
const assert=require("node:assert/strict")
const pairs=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]],bit=(m,i)=>(m>>i)&1
const pop=m=>{let k=0;while(m){k+=m&1;m>>>=1}return k}
const permutations=[]
function extend(p){if(p.length===4){permutations.push(p);return}for(let j=0;j<4;j++)if(!p.includes(j))extend([...p,j])}
extend([])
const pairIndex=(i,j)=>pairs.findIndex(([a,b])=>(i===a&&j===b)||(i===b&&j===a))
const mask=(i,j)=>1<<pairIndex(i,j)
const rev=x=>{let ans=0;for(let j=0;j<6;j++)ans|=bit(x,j)<<(5-j);return ans}
function colMasks(rows,n){return Array.from({length:n},(_,i)=>rows.reduce((m,row,j)=>m+(bit(row,i)<<j),0))}
function orthogMasks(rows){
  if(rows.includes(0))return false
  for(let i=0;i<rows.length;i++)for(let j=0;j<i;j++)if(pop(rows[i]&rows[j])===1)return false
  return true
}
function possibilities(r,s){
  const supports=Array.from({length:4},(_,j)=>bit(r,j)+2*bit(s,j))
  const labels=[]
  const all=new Set()
  function fill(i){
    if(i===4){
      const common=labels.filter((_,j)=>supports[j]===3)
      if(common.length && new Set(common).size<2)return
      let m=0
      pairs.forEach(([a,b],j)=>{if(supports[a]&&supports[b]&&labels[a]!==labels[b])m|=1<<j})
      if(m!==0)all.add(m)
      return
    }
    if(supports[i]<3){labels.push(supports[i]);fill(i+1);labels.pop();return}
    const options=[...new Set(labels.filter(t=>t>=3)),i+3]
    for(const t of options){labels.push(t);fill(i+1);labels.pop()}
  }
  fill(0)
  return [...all]
}
const options=Array.from({length:16},(_,r)=>Array.from({length:16},(_,s)=>possibilities(r,s)))
function reorder(m,p){return p.reduce((a,index,j)=>a+(bit(m,index)<<j),0)}
function canonical(rows){const codes=permutations.map(p=>rows.map(r=>reorder(r,p)).sort((a,b)=>a-b).join(","))
  return codes.sort()[0]
}
const reps=new Map()
for(let a=1;a<16;a++)for(let b=a;b<16;b++)for(let c=b;c<16;c++)for(let d=c;d<16;d++){
  const x=[a,b,c,d];if(!orthogMasks(x)||!orthogMasks(colMasks(x,4)))continue
  if(!permutations.some(p=>p.every((j,i)=>bit(x[i],j))))continue
  const id=canonical(x);if(!reps.has(id))reps.set(id,x)
}
const bad=[],counts={supports:reps.size,compounds:0,pass:0,fail:0}
for(const rows of reps.values()){
  const cols=colMasks(rows,4)
  const may=pairs.map(([i,j])=>options[rows[i]][rows[j]])
  const colMay=pairs.map(([i,j])=>options[cols[i]][cols[j]])
  const possibilities=[0,1,2].map(i=>may[i].filter(w=>may[5-i].includes(rev(w))))
  for(const a of possibilities[0])for(const b of possibilities[1])for(const c of possibilities[2]){
    const M=[a,b,c,rev(c),rev(b),rev(a)],N=colMasks(M,6)
    if(!N.every((m,j)=>colMay[j].includes(m)))continue
    if(!orthogMasks(M)||!orthogMasks(N))continue
    counts.compounds++
    if(permutations.some(p=>p.every((j,i)=>bit(rows[i],j)) &&
        [0,1,2].every(t=>M[t]&mask(p[pairs[t][0]],p[pairs[t][1]]))))counts.pass++
    else{counts.fail++;bad.push([rows,M])}
  }
}
assert.deepEqual(counts,{supports:16,compounds:405,pass:405,fail:0})
console.log(JSON.stringify(counts))
