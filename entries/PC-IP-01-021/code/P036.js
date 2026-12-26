"use strict"
const assert=require("node:assert/strict")
const ints=rows=>rows.map(r=>r.map(BigInt))
const dot=(a,b)=>a.reduce((t,v,i)=>t+v*b[i],0n)
function check(normals,masses,parent) {
  const gram=normals.map(x=>normals.map(y=>dot(x,y)))
  for(let j=0;j<normals[0].length;j++)
    assert.equal(dot(masses,normals.map(x=>x[j])),0n)
  const stable=gram.map((row,i)=>row.every((y,j)=>j===i || y<row[i]))
  assert.deepEqual(stable,gram.map((_,i)=>i===0))
  for(let i=1;i<parent.length;i++)assert(gram[i][parent[i]]>gram[i][i])
}
const arm=[[5,10],[-2,8],[-5,5],[-6,3],[-6,2]]
const seed=ints([[24,0],...arm,...arm.map(([x,y])=>[x,-y])])
const a=seed.map(([x,y])=>[11n*x+4n,11n*y])
const tree=[-1,0,1,2,3,4,0,6,7,8,9]
const gaps=a.slice(1).map((row,j)=>dot(row,a[tree[j+1]])-dot(row,row))
assert.deepEqual(gaps.slice(0,5),[231n,550n,132n,44n,242n])
assert.deepEqual(gaps.slice(0,5),gaps.slice(5))
for(const n of [11,12,13,14,15,16,20,31,51]) {
  const N=BigInt(n), m=BigInt(n-11)
  const vectors=Array.from({length:n},(_,i)=>{
    let plane
    if(m===0n)plane=a[i].map(x=>x*N)
    else if(i===0)plane=a[0].map(x=>99n*m*N*x)
    else if(i<11)plane=a[i].map(x=>100n*m*N*x)
    else plane=a[0].map(x=>N*x)
    return [...plane,...Array.from({length:n},(_,j)=>(i===j?N:0n)-1n)]
  })
  check(vectors,Array(n).fill(1n),[...tree,...Array(n-11).fill(0)])
}
const z=ints([[100000,0],[18827,39092],[-9410,30327],[-20039,19265],[-23846,11014],
 [18528,-38851],[-9881,-29251],[-20174,-17105],[-23243,-7239],[-23243,-7239]])
const p=[-1,0,1,2,3,0,5,6,7,7]
const q=p.map((_,i)=>[0,1,5].includes(i)?190n:201n)
const total=q.reduce((x,y)=>x+y,0n), s=[0,1].map(j=>dot(q,z.map(x=>x[j])))
assert.equal(total,1977n)
assert.deepEqual(s,[414n,-38n])
const plane=z.map(row=>row.map((v,j)=>total*v-s[j]))
const loadedMargins=plane.slice(1).map((x,j)=>dot(x,z[p[j+1]])-dot(x,z[j+1]))
assert(loadedMargins.every(x=>x>0n))
const vectors=plane.map((row,i)=>[...row.map(x=>x*total),
  ...q.map((v,j)=>(j===i?total:0n)-v)])
check(vectors,q,p)
console.log(JSON.stringify({seedMargins:gaps.slice(0,5).map(Number),loadedMargins:loadedMargins.map(Number),
  testedDimensions:[10,11,12,13,14,15,19,30,50]}))
