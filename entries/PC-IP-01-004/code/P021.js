function check(m){const Z0=n=>new Map(n?[[0,BigInt(n)]]:[]),one=Z0(1),U=new Map([[1,1n]]),W=new Map([[64,1n]]);let add=(x,y,sg=1n)=>{let a=new Map(x);for(let [i,v]of y){let t=(a.get(i)||0n)+sg*v;if(t)a.set(i,t);else a.delete(i)}return a},sub=(x,y)=>add(x,y,-1n),mul=(...args)=>args.reduce((x,y)=>{let a=new Map;for(let [i,p] of x)for(let [j,q] of y)a.set(i+j,(a.get(i+j)||0n)+p*q);for(let [i,p] of a)if(!p)a.delete(i);return a},one),pow=(p,n)=>mul(...Array(n).fill(p)),fac=(n,f)=>mul(...Array.from({length:n},(_,i)=>f(i)));
const D=add(Z0(3),mul(Z0(3),U)),P=add(Z0(3),mul(Z0(2),U)),Q=add(Z0(3),mul(Z0(4),U)),Z=add(Z0(2),mul(Z0(2),W)),X=mul(Z0(15),pow(D,3),Q),Y=mul(Z0(5),P,add(mul(Z0(3),pow(D,2)),pow(U,2)),Q),V=add(Y,mul(Z0(3),pow(U,4))),H=fac(m,k=>add(mul(Z0(k),Z),W));
function coeff(n,j){let a=[1];for(let i=1;i<=n;i++){let b=Array(a.length+1).fill(0);a.forEach((p,j)=>{b[j]+=i*p;b[j+1]+=p});a=b}return Z0(a[j])}
let A=Z0(0);for(let j=0;j<=m;j++){let f=mul(fac(j,k=>add(mul(Z0(k+1),Z),W)),pow(Z,m+1-j),pow(P,j+1),pow(X,j+2));A=add(A,mul(coeff(m,j),f,pow(mul(Z0(2),U,Y),m-j)));if(j<m)A=sub(A,mul(Z0(m),coeff(m-1,j),f,Q,V,pow(mul(Z0(2),U,V),m-1-j)))}
let VQ=mul(H,pow(V,m+1),pow(Q,m+1));A=sub(A,mul(VQ,add(mul(sub(Z,W),X),mul(W,V))));
if(m===1)A=add(mul(Z0(2),Z,X,A),mul(VQ,W,sub(Z,W),pow(sub(X,V),2)));
if([...A.values()].some(x=>x<=0n))throw Error('negative');return [m,Math.max(...[...A.keys()].map(k=>k%64)),Math.max(...[...A.keys()].map(k=>k>>6)),A.size]}
console.log([1,2,3].map(check));
