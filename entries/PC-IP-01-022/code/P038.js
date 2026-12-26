"use strict"
const assert=require("node:assert/strict")
const n=6, full=(1<<n)-1
const indices=Array.from({length:n},(_,i)=>i)
const h=indices.map(i=>indices.map(j=>1-3*Number(i===j)))
const dot=(x,y)=>x.reduce((v,a,j)=>v+a*y[j],0)
const mask=x=>x.reduce((v,a,j)=>v+(a===0?0:1<<j),0)
const transform=x=>h.map(row=>dot(row,x))
for(const i of indices)for(const j of indices)assert.equal(dot(h[i],h[j]),9*Number(i===j))
const game=[]
function add(x,left,right) {
  assert.equal(mask(x),left)
  assert.equal(mask(transform(x)),right)
  game.push([left,right])
}
for(let s=1;s<full;s++) {
  const subset=indices.filter(i=>s&(1<<i))
  if(subset.length===2){
    const [a,b]=subset
    add(indices.map(j=>Number(j===a)-Number(j===b)),s,s)
  }
  if(subset.length===3)add(indices.map(i=>Number(subset.includes(i))),s,full^s)
}
assert.equal(game.length,35)
const flags=indices.map(i=>indices.map(j=>game.reduce((v,[a,b],k)=>
    (a&(1<<i))&&(b&(1<<j))?v|(1n<<BigInt(k)):v,0n)))
const target=(1n<<BigInt(game.length))-1n
const cover=list=>list.reduce((x,[i,j])=>x|flags[i][j],0n)
const eight=[[0,0],[0,2],[1,0],[2,2],[2,4],[3,3],[4,1],[5,5]]
assert.equal(cover(eight),target)
let candidates=0, perfect=0
const choices=flags.flat()
function finish(first,remaining,covered) {
  if(remaining===0){candidates++; if(covered===target)perfect++; return}
  for(let j=first;j<=choices.length-remaining;j++)
    finish(j+1,remaining-1,covered|choices[j])
}
finish(0,7,0n)
assert.equal(candidates,8347680)
assert.equal(perfect,0)
console.log(JSON.stringify({preparations:game.length,candidates,perfect,minimum:eight.length}))
