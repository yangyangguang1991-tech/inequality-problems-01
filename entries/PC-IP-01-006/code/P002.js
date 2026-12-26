function g(a,b){return b?g(b,a%b):a<0n?-a:a}
function Q(a,b=1n){a=BigInt(a);b=BigInt(b);let k=g(a,b)*(b<0n?-1n:1n);return [a/k,b/k]}
const add=(a,b)=>Q(a[0]*b[1]+a[1]*b[0],a[1]*b[1]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),neg=a=>[-a[0],a[1]],str=a=>a[1]===1n?String(a[0]):a.join('/');
function bin(n,k){let v=1n;for(let t=1;t<=k;t++)v=v*BigInt(n+1-t)/BigInt(t);return v}

function alt(l,p,K){const r=add(p,Q(-1)),b=div(Q(1),p),s=add(Q(1),neg(b)),N=l+K,M=N+l;
const zero=n=>Array.from({length:n+1},()=>Q(0));
function times(a,b,n){return zero(n).map((_,i)=>{let z=Q(0);for(let k=0;k<=i;k++)z=add(z,mul(a[k]||Q(0),b[i-k]||Q(0)));return z})}
let total=zero(N), C=Q(1);for(let h=0;h<l;h++)C=mul(C,add(s,Q(h)));
for(let j=0;j<=l;j++){let D=zero(M);
for(let k=0;k<=l;k++){let v=j-k,f=[Q(1)];for(let i=1;i<=M;i++)f[i]=mul(f[i-1],mul(Q(v,i),add(s,Q(1-i))));for(let i=1;i<l;i++)f=times(f,[Q(1),Q(v-i)],M);
for(let i=0;i<=M;i++)D[i]=add(D[i],mul(f[i],Q(k%2?-bin(l,k):bin(l,k))))}
if(D.slice(0,l).some(q=>q[0]!==0n)||str(D[l])!==str(C))throw Error('inner');
let f=D.slice(l).map(v=>div(v,C)),g=[Q(1)];
for(let i=1;i<=N;i++){let z=Q(0);for(let k=1;k<=i;k++)z=add(z,mul(add(mul(p,Q(k,i)),Q(-1)),mul(f[k],g[i-k])));g.push(z)}
total=total.map((v,i)=>add(v,mul(g[i],Q(j%2?-bin(l,j):bin(l,j)))))}
for(let i=1;i<l;i++){let d=[Q(1)];for(let k=1;k<=N;k++)d[k]=mul(d[k-1],mul(Q(i,k),add(r,Q(k-1))));total=times(total,d,N)}
if(total.slice(0,l).some(q=>q[0]!==0n)||str(total[l])!==str(C))throw Error('outer');return total.slice(l).map(v=>div(v,C))}
let results=[];let tests=0;for(let l=1;l<=6;l++)for(let p0 of [2,3,4,7]){let p=Q(p0),v=alt(l,p,10);for(let i=0;i<v.length;i++)if(v[i][0]<0n||(l>1&&v[i][0]===0n))throw Error("sign");let a1=mul(Q(l*(l-1),2),add(p,div(Q(1),add(Q(l),neg(div(Q(1),p))))));if(str(a1)!==str(v[1]))throw Error("first coefficient");tests++}
console.log({tests,rellich3:alt(2,Q(3),4).map(str),rellich11over10:alt(2,Q(11,10),3).map(str)});
