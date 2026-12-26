"use strict"
// AE2. Closed intervals. Each endpoint is an integer divided by 10^12.
const assert=require("node:assert/strict")
const D=10n**12n
function div(a,b){assert(b>0n);return a>=0n?a/b:-((-a+b-1n)/b)}
function sqrt(n){
 assert(n>=0n)
 if(n<2n)return n
 let x=1n<<BigInt(Math.ceil(n.toString(2).length/2))
 for(;;){let y=(x+n/x)/2n;if(y>=x){assert(x*x<=n&&(x+1n)*(x+1n)>n);return x}x=y}
}
const q=(a,b=1)=>{let u=BigInt(a)*D,v=BigInt(b);return [div(u,v),-div(-u,v)]}
const z=q(0),o=q(1),h=q(1,2),r0=q(147,1000)
const min=(...args)=>args.reduce((a,b)=>a<b?a:b),max=(...args)=>args.reduce((a,b)=>a>b?a:b)
const plus=(...args)=>args.reduce(([a,b],[c,d])=>[a+c,b+d])
const sub=([a,b],[c,d])=>[a-d,b-c]
const times=(...args)=>args.reduce(([a,b],[c,d])=>{
 const v=[a*c,a*d,b*c,b*d];return [div(min(...v),D),-div(-max(...v),D)]
})
const inv=([a,b])=>{assert(a>0n);return [div(D*D,b),-div(-D*D,a)]}
const power=(x,n)=>{let a=o;while(n--)a=times(a,x);return a}
const sq=x=>power(x,2),tw=x=>times(q(2),x),bar=x=>sub(o,x)
const root=([a,b])=>[sqrt(max(a,0n)*D),sqrt(max(b,0n)*D)+1n]
const pmax=(...args)=>[max(...args.map(x=>x[0])),max(...args.map(x=>x[1]))]
function setup(c,m){
 let n=times(q(1,4),plus(q(3),sq(c))),S=times(q(1,4),plus(q(3),c))
 let T=tw(S),L=tw(sub(S,q(m===4?83:64,1000)))
 let b=bar(c),P=inv(n),y=bar(times(q(1,4),sq(b),P)),v=times(h,b,P),w=sub(P,o)
 let C=times(q(1,4),plus(o,times(q(3),plus(power(y,m),power(v,m),power(w,m)))))
 return {n,S,T,L,C,m,c}
}
function run(m,j){
 let stats={m,j,leaves:0,depth:0,geometry:0,margin:null}
 const large=j===0,g=q(1,j||1),H=power(h,m/2-1)
 function check(c,t){
  let {n,S,T,L,C}=setup(c,m)
  let x=bar(t)
  if(large){
   let U=pmax(...[sq(x),plus(sq(x),times(r0,t))].map(u=>
     plus(H,sq(u),times(tw(r0),x,bar(u)),sub(z,times(H,u)))))
   return C[0]-max(H[1],U[1])
  }
  if(j===16 || (j===8&&m===6))return C[0]-plus(H,times(g,bar(H)))[1]
  let W=times(n,x),X=tw(W),R=[r0[1]]
  if(j===1){
   let list=[]
   if(W[0]<=sq(times(h,L))[1]){
    let a=root(W)
    list.push(times(inv(n),pmax(sq(bar(a)),times(a,sub(S,a))))[1])
   }
   if(X[0]<=o[1]){
    let a=root(X)
    list.push(times(inv(tw(n)),pmax(sq(sub(L,a)),bar(a),sq(times(h,sub(T,a)))))[1])
   }
   if(!list.length)return null
   R.push(max(...list))
  }
  if(j===2&&X[0]>times(h,T,L)[1]){
   if(X[0]>plus(o,sq(sub(L,o)))[1])return null
   assert(X[0]>o[1]&&tw(X)[0]>sq(L)[1])
   let u=times(h,plus(L,root(sub(tw(X),sq(L))))),v=sub(L,u),d=root(sub(X,o)),M=sub(sub(T,o),d)
   R.push(times(inv(tw(n)),pmax(sq(M),plus(sq(bar(u)),sq(v)),
          times(q(2),bar(u),bar(d)),plus(bar(u),times(v,M))))[1])
  }
  if(j===4){
   let w=pmax(plus(o,times(h,sq(tw(sub(L,o))))),
      plus(o,times(sub(T,o),sub(L,o))),times(h,sq(T)))
   if(X[0]>w[1])return null
  }
  if(j===8&&c[1]<=q(1,10)[0]&&t[1]<=q(1,100)[0])return null
  let b=min(t[1],...R);assert(b>=0n)
  let r=[b,b],u=min(h[1],bar(sq(sub(x,r)))[1]),s=power([u,u],m/2-1)
  let a=times(tw(r),r0)
  let B=[z,times(r,t)].map(E=>{
   let c2=plus(sq(x),E),tr=times(tw(r),sub(times(r0,t),E))
   let J=m===4?
    plus(power(x,4),times(q(6),sq(x),E),times(sub(times(q(4),x),tw(r)),tr),
         times(a,sq(t)),times(sub(E,a),E)):
    plus(power(x,6),times(q(15),power(x,4),E),times(q(20),power(x,3),tr),
         times(E,sq(t),plus(times(q(15),sq(x)),times(q(6),x,t),sq(t))))
   return plus(times(g,J),s,times(sub(times(H,bar(g)),s),c2))
  })
  return C[0]-pmax(...B)[1]
 }
 function visit(c,t,depth){
   let delta=check(c,t)
   if(delta===null||delta>0n){
    stats.leaves++;stats.depth=Math.max(stats.depth,depth)
    if(delta===null)stats.geometry++
    else stats.margin=stats.margin===null?Number(delta):Math.min(stats.margin,Number(delta))
    return
   }
   assert(depth<34,JSON.stringify([m,j,...c.map(Number),...t.map(Number),Number(delta)]))
   let first=depth%2===1||j===16||(j===8&&m===6)
   let [a,b]=first?c:t,d=(a+b)/2n
   for(let w of [[a,d],[d,b]])visit(first?w:c,first?t:w,depth+1)
 }
 visit([0n,q(m===4?30:22,100)[1]],large?[h[0],o[1]]:[0n,h[1]],0)
 return stats
}
let rows=[]
for(let m of [4,6])for(let j of [0,1,2,4,8,16])rows.push(run(m,j))
console.log(JSON.stringify({leaves:rows.reduce((a,v)=>a+v.leaves,0),rows}))
