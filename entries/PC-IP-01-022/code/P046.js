"use strict"
const assert=require("node:assert/strict")
const bits=x=>x===0?0:1+bits(x&(x-1))
function construction(d,t){
  return [...Array.from({length:d-2},(_,i)=>[i+2,i+2]),...Array.from({length:t},(_,i)=>[i,(i+1)%t])]
}
function states(d){
  const all=(1<<d)-1,result=[]
  for(let m=1;m<=all;m++){
    if(bits(m)===2)result.push([m,m])
    if(bits(m)*2===d)result.push([m,all^m])
  }
  return result
}
function works(edge,state){return Boolean((state[0]&(1<<edge[0]))&&(state[1]&(1<<edge[1])))}
const checked=[]
for(const d of [6,8,10,12,14,16,18]){
  const h=d/2,edges=construction(d,h+1),q=states(d)
  assert.equal(edges.length,3*h-1)
  assert(q.every(x=>edges.some(e=>works(e,x))))
  for(let k=0;k<=d;k++){
    const pairs=k*(k-1)/2,minArcs=h+1+Math.max(0,pairs-k)
    assert(d-k+minArcs>=3*h-1||(k===3&&minArcs===h+1))
  }
  checked.push(q.length)
}
// A separate unrestricted exact covering search on the six-dimensional finite witness.
const d=6,q=states(d),pairs=Array.from({length:d*d},(_,i)=>[Math.floor(i/d),i%d])
const cover=pairs.map(e=>q.reduce((acc,x,i)=>acc|(works(e,x)?1n<<BigInt(i):0n),0n))
const byState=q.map((x,i)=>cover.filter(t=>t&(1n<<BigInt(i))))
const memo=new Map()
function possible(left,k){
  if(left===0n)return true
  if(k===0)return false
  const key=left.toString()+"/"+k
  if(memo.has(key))return memo.get(key)
  let choice
  for(let i=0;i<q.length;i++)if((left&(1n<<BigInt(i)))&&(!choice||byState[i].length<choice.length))choice=byState[i]
  const ans=choice.some(t=>possible(left&~t,k-1))
  memo.set(key,ans);return ans
}
const all=(1n<<BigInt(q.length))-1n
assert.equal(possible(all,7),false);assert.equal(possible(all,8),true)
console.log(JSON.stringify({evenDimensions:[6,8,10,12,14,16,18],preparations:checked,sixMinimum:8}))
