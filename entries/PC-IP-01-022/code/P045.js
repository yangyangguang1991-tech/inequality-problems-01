"use strict"
const assert=require("node:assert/strict")
const five=[0,1,2,3,4],bits=x=>x?1+bits(x&(x-1)):0
function choose(a,k){return k===0?[[]]:a.flatMap((x,i)=>choose(a.slice(i+1),k-1).map(t=>[x,...t]))}
const perm=a=>!a.length?[[]]:a.flatMap((x,i)=>perm(a.filter((_,j)=>i!==j)).map(t=>[x,...t]))
const mask=t=>t.reduce((s,i)=>s|1<<i,0),PAIR=choose(five,2),P=perm(five)
const two=PAIR.map(mask),three=choose(five,3).map(mask),four=choose(five,4).map(mask)
const set=m=>five.filter(i=>m&(1<<i))
const index=new Map(two.map((a,i)=>[a,i]))
function supports(){
 const maps=P.map(p=>Array.from({length:32},(_,v)=>mask(five.filter(k=>v&(1<<p[k])))))
 const seen=new Set(), ans=[]
 function extend(a,m){
   if(a.length<5){for(let v=m;v<32;v++)extend([...a,v],v);return}
   const key=a.join(",");if(seen.has(key))return
   const b=five.map(j=>mask(five.filter(i=>a[i]&(1<<j))))
   if(b.includes(0)||[a,b].some(t=>PAIR.some(([i,j])=>bits(t[i]&t[j])===1)))return
   if(!P.some(p=>five.every(i=>a[i]&(1<<p[i]))))return
   ans.push(a);for(const mp of maps)seen.add(a.map(r=>mp[r]).sort((x,y)=>x-y).join(","))
 }
 extend([],1);return ans
}
function constraints(rows,level=1){
 const T=1001,F=-T,raw=new Map()
 function add(l){
   if(l.includes(T))return
   const s=[...new Set(l.filter(x=>x!==F))].sort((a,b)=>a-b)
   if(s.some(x=>s.includes(-x)))return
   raw.set(s.join(","),s)
 }
 const u=(i,j)=>rows[i]&(1<<j)?T:F
 function minor(I,J){
   const sz=bits(I)
   if(sz===5)return T
   if(sz>2)return minor(31^I,31^J)
   if(sz===1)return u(set(I)[0],set(J)[0])
   return 1+10*index.get(I)+index.get(J)
 }
 function oneForbidden(terms){ // An alternating identity cannot have exactly one nonzero monomial.
   const ts=terms.filter(t=>!t.includes(F)).map(t=>[...new Set(t.filter(x=>x!==T))])
   for(let i=0;i<ts.length;i++){
     const other=ts.filter((_,j)=>j!==i)
     function expand(k,c){
       if(k===other.length){add(c);return}
       for(const x of other[k])expand(k+1,[...c,x])
     }
     expand(0,ts[i].map(x=>-x))
   }
 }
 for(const flip of [false,true]){
   const r=(i,j)=>flip?u(j,i):u(i,j)
   const h=(a,b)=>flip?minor(b,a):minor(a,b)
   for(const I of two){
     const [i,j]=set(I),common=five.filter(k=>r(i,k)===T&&r(j,k)===T)
     if(common.length)add(choose(common,2).map(c=>h(I,mask(c))))
     for(const J of two){
       const [k,l]=set(J)
       const straight=r(i,k)===T&&r(j,l)===T, cross=r(i,l)===T&&r(j,k)===T
       if(!straight||!cross)add([(straight||cross?1:-1)*h(I,J)])
     }
     for(const t of choose(common,3))oneForbidden(choose(t,2).map(p=>[h(I,mask(p))]))
   }
   if(level>=1)for(const list of [three,four])for(const I of list)for(const J of list)for(const i of set(I))
      oneForbidden([[h(I,J)],...set(J).filter(j=>r(i,j)===T).map(j=>[h(I^(1<<i),J^(1<<j))])])
   if(level>=2&&!flip)for(const I of three)for(const J of three)for(const i of set(I))for(const j of set(J)){
      const [a,b]=set(I^(1<<i)),[c,d]=set(J^(1<<j))
      const h2=(s,t)=>h((1<<i)|(1<<s),(1<<j)|(1<<t))
      oneForbidden([[r(i,j),h(I,J)],[h2(a,c),h2(b,d)],[h2(a,d),h2(b,c)]])
   }
 }
 for(const p of P)if(five.every(i=>u(i,p[i])===T))add(PAIR.map(z=>-minor(mask(z),mask(z.map(i=>p[i])))))
 return [...raw.values()]
}
function infeasible(clauses){
 const n=100,freq=Array.from({length:n+1},()=>[0,0]),status=new Int8Array(n+1)
 let nodes=0
 function visit(){
   nodes++
   const made=[]
   function put(t){const i=Math.abs(t);status[i]=Math.sign(t);made.push(i)}
   let choice=0,polarity=1,score=0
   for(;;){
     let changed=false,unsat=false
     for(const p of freq){p[0]=0;p[1]=0}
     for(const c of clauses){
       let free=0,single=0,sat=false
       for(const x of c){
         const s=status[Math.abs(x)]
         if(!s){free++;single=x}
         else if(s===Math.sign(x)){sat=true;break}
       }
       if(sat)continue
       if(!free){unsat=true;break}
       if(free===1){put(single);changed=true;continue}
       if(!changed){const w=2**(-Math.min(free,12));for(const x of c)if(!status[Math.abs(x)])freq[Math.abs(x)][x>0?1:0]+=w}
     }
     if(unsat){for(const i of made)status[i]=0;return true}
     if(changed)continue
     for(let i=1;i<=n;i++)if(!status[i]){
       const [a,b]=freq[i],value=(a+.02)*(b+.02)+a+b
       if(a+b>0&&value>score){score=value;choice=i;polarity=b>a?1:-1}
     }
     break
   }
   if(!choice){for(const i of made)status[i]=0;return false}
   status[choice]=polarity
   const first=visit()
   status[choice]=-polarity
   const both=first&&visit()
   status[choice]=0;for(const i of made)status[i]=0
   return both
 }
 return {infeasible:visit(),nodes}
}
const S=supports()
assert.equal(S.length,96)
let count=0,max=0
for(const rows of S){
  const num=rows.reduce((t,x)=>t+bits(x),0),r=infeasible(constraints(rows,num>=24?2:1))
  assert(r.infeasible);count+=r.nodes;max=Math.max(max,r.nodes)
}
assert.equal(count,21728);assert.equal(max,11739)
console.log(JSON.stringify({profiles:S.length,nodes:count,largest:max,unresolved:0}))
