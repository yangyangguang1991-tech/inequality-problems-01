"use strict"
const assert=require("node:assert/strict")
const I=BigInt
const factorial=[1n]
for(let k=1;k<=10;k++)factorial.push(factorial[k-1]*I(k))

// Exact weighted sum over unordered occupancy vectors, including every tie.
let laws=0,occupancies=0,infeasible=0,thresholdTies=0
function checkLaw(r,m,p,q) {
  const n=r+1,top=I(p)**I(m-1)
  const sites=Array.from({length:m},(_,j)=>top-I(p)**I(m-1-j)*I(q)**I(j))
  const masses=Array.from({length:m},(_,j)=>I(1+(j*r+m)%5))
  const sum=masses.reduce((a,b)=>a+b,0n),counts=Array(m).fill(0)
  const feasible=(I(r*q-p)*I(p)**I(m-1)<I(r-1)*I(q)**I(m))
  if(I(r*q-p)*I(p)**I(m-1)===I(r-1)*I(q)**I(m))thresholdTies++
  let wins=0n,total=0n
  function visit(i,left){
    if(i<m-1){
      for(let j=0;j<=left;j++){counts[i]=j;visit(i+1,left-j)}
      return
    }
    counts[i]=left
    const all=sites.reduce((s,x,j)=>s+I(counts[j])*x,0n)
    let weight=factorial[n],successful=0
    for(let j=0;j<m;j++)weight/=factorial[counts[j]]
    for(let j=0;j<m;j++){
      weight*=masses[j]**I(counts[j])
      if(I(p)*sites[j]>I(q)*(all-sites[j]))successful+=counts[j]
    }
    total+=weight
    wins+=weight*I(successful)
    occupancies++
  }
  visit(0,n)
  let tail=sum,minimum=0n
  for(const a of masses){minimum+=a*tail**I(n-1);tail-=a}
  assert(total===sum**I(n))
  const full=I(n)*(total-minimum)
  assert(wins<=full && (wins===full)===feasible)
  laws++
  if(!feasible)infeasible++
}
for(let r=2;r<=6;r++)for(let m=2;m<=7;m++){
  for(const q of [2,4,16,256])checkLaw(r,m,r*q-1,q)
  checkLaw(r,m,r,1)
  if(r>=3)checkLaw(r,m,r-1,1)
}

// For two active target labels and a zero label, compare all support
// requirements with the Perron test by independent rational interval witnesses.
const rows=[]
for(let a=0;a<=2;a++)for(let b=0;b<=2-a;b++)rows.push([a,b])
const options=1<<rows.length
let patternTests=0
for(const [p,q] of [[1,1],[6,5],[7,5],[3,2],[7,4],[2,1]]){
  const cuts=[[0,1]]
  for(const [a,b] of rows){
    if(p>q*a && b)cuts.push([q*b,p-q*a])
    if(a && p>q*b)cuts.push([p-q*b,q*a])
  }
  cuts.sort((u,v)=>u[0]*v[1]-v[0]*u[1])
  const ts=[]
  for(let j=1;j<cuts.length;j++){
    const [a,b]=cuts[j-1],[c,d]=cuts[j]
    if(a*d<c*b)ts.push([a+c,b+d])
  }
  const [a,b]=cuts.at(-1)
  ts.push([a+b,b])
  const available=ts.map(([x,y])=>{
    let left=0,right=0
    rows.forEach(([u,v],j)=>{
      const value=q*(u*x+v*y)
      if(p*x>value)left|=1<<j
      if(p*y>value)right|=1<<j
    })
    return [left,right]
  })
  const masks=Array.from({length:options},(_,m)=>{
    const selected=rows.filter((_,j)=>m&(1<<j))
    return selected.length?selected:[[0,0]]
  })
  for(let l=0;l<options;l++)for(let r=0;r<options;r++){
    const direct=available.some(([a,b])=>(l&a)===l&&(r&b)===r)
    const perron=masks[l].every(([a,b])=>masks[r].every(([c,d])=>
      p>q*a && p>q*d && (p-q*a)*(p-q*d)>q*q*b*c))
    assert(direct===perron)
    patternTests++
  }
}

// Check the transfer identity independently by enumerating all spins.
// A matching pair on an edge contributes w=e^(2J), and a mismatch contributes 1.
function gaussianProduct([a,b],[c,d]) { return [a*c-b*d,a*d+b*c] }
function gaussianAdd([a,b],[c,d]) { return [a+c,b+d] }
function gaussianPower(z,n) {
  let value=[1n,0n]
  for(let h=0;h<n;h++) value=gaussianProduct(value,z)
  return value
}
function spinWeight(bits,fields,edges,phase) {
  let weight=1n
  for(const [u,v,w] of edges) if(((bits>>u)&1)===((bits>>v)&1)) weight*=BigInt(w)
  const total=fields.reduce((sum,w)=>sum+w,0)
  let plus=0
  fields.forEach((w,i)=>{if((bits>>i)&1) plus+=w})
  const a=gaussianPower(phase,plus)
  const b=gaussianPower([phase[0],-phase[1]],total-plus)
  return gaussianProduct([weight,0n],gaussianProduct(a,b))
}
function testCover(fields,edges,cut,phase,maxSheets) {
  const n=fields.length,[u,v,w]=cut
  const f=Array.from({length:2},()=>[[0n,0n],[0n,0n]])
  for(let bits=0;bits<(1<<n);bits++) {
    const row=(bits>>u)&1,col=(bits>>v)&1
    f[row][col]=gaussianAdd(f[row][col],spinWeight(bits,fields,edges,phase))
  }
  const mat=f.map(row=>[0,1].map(j=>gaussianAdd(
    gaussianProduct(row[j],[BigInt(w),0n]),row[1-j])))
  const trace=gaussianAdd(mat[0][0],mat[1][1])
  const [ad,ai]=gaussianProduct(mat[0][0],mat[1][1])
  const [bc,bi]=gaussianProduct(mat[0][1],mat[1][0])
  const det=ad-bc
  assert(ai===bi && trace[1]===0n && det>0n)
  let last=2n,current=trace[0]
  for(let k=1;k<=maxSheets;k++) {
    const liftedEdges=[],liftedFields=[]
    for(let i=0;i<k;i++) {
      liftedFields.push(...fields)
      for(const [a,b,s] of edges) liftedEdges.push([i*n+a,i*n+b,s])
      liftedEdges.push([i*n+v,((i+1)%k)*n+u,w])
    }
    let sum=[0n,0n]
    for(let bits=0;bits<(1<<(n*k));bits++) {
      sum=gaussianAdd(sum,spinWeight(bits,liftedFields,liftedEdges,phase))
    }
    assert(sum[0]===current && sum[1]===0n)
    ;[last,current]=[current,trace[0]*current-det*last]
    coverTests++
  }
}
let coverTests=0
const cells=[
  [[1,1],[[0,1,2]],[0,1,5],4],
  [[0,2,1],[[0,1,2],[1,2,3]],[0,2,4],4],
  [[1,0,0,2],[[0,2,3],[0,3,2],[1,2,4],[1,3,2],[2,3,3]],[0,1,4],3],
  [[0,0,1,0,0],[[0,2,2],[2,1,3],[1,3,4],[3,0,3],[3,4,2]],[0,1,2],2]
]
for(const [fields,edges,cut,maxSheets] of cells) {
  for(const phase of [[1n,0n],[0n,1n],[3n,4n],[-5n,12n]]) {
    testCover(fields,edges,cut,phase,maxSheets)
  }
}
console.log(JSON.stringify({laws,occupancies,infeasible,thresholdTies,patternTests,coverTests}))
