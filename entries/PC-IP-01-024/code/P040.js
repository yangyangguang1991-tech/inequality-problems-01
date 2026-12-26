"use strict"
const assert=require("node:assert/strict")
const countBits=new Uint8Array(1<<14)
for(let i=1;i<countBits.length;i++)countBits[i]=countBits[i>>1]+(i&1)
const bit=i=>1<<i
const elems=m=>{const s=[];while(m){const b=m&-m;s.push(31-Math.clz32(b));m^=b}return s}
function threeColor(g) {
  const colors=[0,0,0], full=(1<<g.length)-1
  function visit(left){
    if(!left)return true
    let choice=-1,best=-1,available=0
    for(const i of elems(left)){
      let possible=0
      for(let c=0;c<3;c++)if(!(g[i]&colors[c]))possible|=bit(c)
      if(!possible)return false
      const score=(3-countBits[possible])*16+countBits[g[i]&left]
      if(score>best){choice=i;best=score;available=possible}
    }
    const b=bit(choice)
    for(const c of elems(available)){
      const empty=colors[c]===0
      colors[c]|=b
      if(visit(left^b))return true
      colors[c]^=b
      if(empty)break
    }
    return false
  }
  return visit(full)
}
function canonical(g){
  function refine(cells){
    for(;;){
      const masks=cells.map(cell=>cell.reduce((a,i)=>a|bit(i),0))
      const next=[]
      for(const cell of cells){
        const groups=new Map()
        for(const i of cell){
          const code=masks.map(m=>countBits[g[i]&m]).join(",")
          if(!groups.has(code))groups.set(code,[])
          groups.get(code).push(i)
        }
        for(const key of [...groups.keys()].sort())next.push(groups.get(key))
      }
      if(cells.length===next.length)return next
      cells=next
    }
  }
  function visit(cells){
    cells=refine(cells)
    const k=cells.findIndex(c=>c.length>1)
    if(k<0){
      const order=cells.flat(), rows=order.map(v=>order.reduce((m,w,j)=>m|((g[v]&bit(w))?bit(j):0),0))
      return rows.map(v=>v.toString(16).padStart(4,"0")).join("")
    }
    const cell=cells[k], keys=[]
    for(const i of cell)keys.push(visit([...cells.slice(0,k),[i],cell.filter(j=>i!==j),...cells.slice(k+1)]))
    return keys.sort()[0]
  }
  return visit([g.map((_,i)=>i)])
}
const results=new Map()
function run(n,edgeCap=Infinity){
  let leaves=0,noncolorable=0,roots=0
  for(let D=4;D<n;D++)for(let t=0;t<=Math.floor(D/2);t++){
    const start=D+1, outside=n-start
    if(2*D-2*t>outside || D+3*(n-1)>2*edgeCap)continue
    const sizes=[]
    function choose(k,used){
      if(k===D){
        const singles=sizes.slice(2*t)
        if(singles.some((v,i)=>i && v<singles[i-1]))return
        const couples=[]
        for(let i=0;i<2*t;i+=2){
          if(sizes[i]>sizes[i+1])return
          couples.push(sizes[i]*16+sizes[i+1])
        }
        if(couples.some((v,i)=>i && v<couples[i-1]))return
        make()
        return
      }
      const matched=Number(k<2*t)
      for(let v=2-matched;v<=D-1-matched && v+used<=outside;v++){
        sizes.push(v);choose(k+1,v+used);sizes.pop()
      }
    }
    function make(){
      roots++
      const g=Array(n).fill(0)
      function flip(i,j){g[i]^=bit(j);g[j]^=bit(i)}
      for(let i=1;i<=D;i++)flip(0,i)
      for(let i=0;i<t;i++)flip(1+2*i,2+2*i)
      let j=start
      for(let i=0;i<D;i++)for(let c=0;c<sizes[i];c++)flip(i+1,j++)
      function rows(i){
        if(Number.isFinite(edgeCap) && g.reduce((s,v)=>s+Math.max(3,countBits[v]),0)>2*edgeCap)return
        if(i===n){
          leaves++
          if(threeColor(g))return
          noncolorable++
          const key=canonical(g)
          if(!results.has(key))results.set(key,[...g])
          return
        }
        function fill(j){
          const deg=countBits[g[i]]
          if(deg+n-j<3)return
          if(j===n || deg===D){if(deg>=3)rows(i+1);return}
          fill(j+1)
          if(countBits[g[j]]===D)return
          // An extra edge closes a 4-cycle exactly when a length-three path already exists.
          for(const k of elems(g[i]))if(g[k]&g[j])return
          flip(i,j);fill(j+1);flip(i,j)
        }
        fill(i+1)
      }
      rows(start)
    }
    choose(0,0)
  }
  return {n,roots,leaves,noncolorable,types:[...results.values()].filter(g=>g.length===n).length}
}
const counts=Array.from({length:10},(_,i)=>run(i+4))
counts.push(run(14,23))
const enumerate=(n,edges)=>{const g=Array(n).fill(0);for(const [i,j] of edges){g[i]|=bit(j);g[j]|=bit(i)}return g}
function drop(g,k){const list=g.map((_,i)=>i).filter(i=>i!==k);return list.map(i=>list.reduce((m,j,t)=>m|((g[i]&bit(j))?bit(t):0),0))}
function alpha(g){let maximum=0,independent=0
  for(let m=1;m<(1<<g.length);m++)if(countBits[m]>maximum && g.every((v,i)=>!(m&bit(i))||!(m&v))){maximum=countBits[m];independent=m}
  return {maximum,independent:elems(independent)}
}
const edges=[]
for(let i=0;i<6;i++){
 edges.push([i,(i+1)%6],[i,6+i],[(i+1)%6,6+i])
 if(i<3)edges.push([6+i,9+i])
}
const H=enumerate(12,edges)
const rays=[]
for(const x of [-1,0,1])for(const y of [-1,0,1])for(const z of [-1,0,1]){
 const v=[x,y,z];if(v.find(a=>a!==0)===1)rays.push(v)
}
const yo=rays.map((v,i)=>rays.reduce((m,w,j)=>m|((i!==j&&v.reduce((t,x,k)=>t+x*w[k],0)===0)?bit(j):0),0))
const u=rays.findIndex(v=>String(v)==="0,1,-1"),v=rays.findIndex(v=>String(v)==="0,1,1")
const deleted=[...yo];deleted[u]^=bit(v);deleted[v]^=bit(u)
assert.equal(rays.length,13);assert(yo[u]&bit(v))
const hKey=canonical(H), yKey=canonical(yo), dKey=canonical(deleted)
assert(!threeColor(H)&&!threeColor(yo)&&!threeColor(deleted))
assert(results.has(hKey)&&results.has(yKey)&&results.has(dKey))
const edgesOf=g=>g.reduce((m,r)=>m+countBits[r],0)/2
function hasH(g){
 if(g.length===12)return canonical(g)===hKey
 const excluded=g.length-12, list=g.map((_,i)=>i)
 if(excluded===1)return list.some(i=>canonical(drop(g,i))===hKey)
 return list.some((i,pos)=>list.slice(pos+1).some(j=>canonical(drop(drop(g,j),i))===hKey))
}
const others=[...results.values()].filter(g=>g.length===13 && ![yKey,dKey].includes(canonical(g)))
assert(others.length===1&&hasH(others[0]))
const order14=[...results.values()].filter(g=>g.length===14)
const feasible14=order14.filter(g=>!hasH(g))
assert(feasible14.every(g=>edgesOf(g)>=23))
const independence=alpha(deleted);assert.equal(independence.maximum,5)
assert.equal(alpha(yo).maximum,5);assert.equal(edgesOf(deleted),23)
const centers=rays.map((_,i)=>i).filter(i=>!independence.independent.includes(i))
const groups=centers.map(c=>({center:c,leaves:[]}))
for(let i=0;i<deleted.length;i++)for(const j of elems(deleted[i]))if(i<j){
 const root=centers.includes(i)?i:j
 groups.find(g=>g.center===root).leaves.push(root===i?j:i)
}
assert(groups.every(t=>t.leaves.length))
assert.equal(groups.reduce((s,g)=>s+g.leaves.length+1,0),31)
for(let i=0;i<deleted.length;i++)for(const j of elems(deleted[i]))if(i<j){
 const k=deleted.slice();k[i]^=bit(j);k[j]^=bit(i);assert(threeColor(k))
}
assert.deepEqual(counts.slice(-3).map(x=>[x.roots,x.leaves,x.noncolorable,x.types]),
 [[9,1120,4,1],[17,45656,152,3],[27,896160,0,0]])
console.log(JSON.stringify({through13:counts.slice(0,10).reduce((s,c)=>s+c.leaves,0),
 order14Max23:counts.at(-1).leaves,types12:1,types13:3,preparations:rays.length,settings:centers.length,promises:31,groups}))
