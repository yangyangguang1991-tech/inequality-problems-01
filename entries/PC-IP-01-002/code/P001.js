function g(a,b){return b?g(b,a%b):a<0n?-a:a}
function Q(a,b=1n){a=BigInt(a);b=BigInt(b);let k=g(a,b)*(b<0n?-1n:1n);return [a/k,b/k]}
const add=(a,b)=>Q(a[0]*b[1]+a[1]*b[0],a[1]*b[1]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),neg=a=>[-a[0],a[1]],str=a=>a[1]===1n?String(a[0]):a.join('/');
function bin(n,k){let v=1n;for(let t=1;t<=k;t++)v=v*BigInt(n+1-t)/BigInt(t);return v}
function run(L,p,K){let b=div(Q(1),p),r=add(p,Q(-1)),N=L+K;let S=Array.from({length:N+1},()=>Q(0));
for(let m=0;m<=L;m++){let H=Array.from({length:N+1},(_,j)=>Q(j===0?1:0));
for(let i=0;i<L;i++){let f=[Q(1)],c=add(Q(i),i<m?b:Q(0));for(let j=1;j<=N;j++)f.push(mul(f[j-1],mul(c,div(add(r,Q(j-1)),Q(j)))));H=H.map((_,k)=>f.slice(0,k+1).reduce((u,z,j)=>add(u,mul(z,H[k-j])),Q(0)))}
S=S.map((s,k)=>add(s,mul(H[k],Q((L-m)%2?-bin(L,m):bin(L,m)))))}
let C=Q(1);for(let i=0;i<L;i++)C=mul(C,add(mul(r,b),Q(i)));if(!S.slice(0,L).every(z=>z[0]===0n)||str(S[L])!==str(C)||!S.slice(L).every(z=>z[0]>0n))throw Error('coefficient test');let out=S.slice(L).map(v=>div(v,C));if(str(out[1])!==str(mul(Q(L,2),add(Q(1),mul(p,Q(L-1))))))throw Error('A1');return out.map(str)}
let tests=0;for(let L=1;L<=6;L++)for(const p of [Q(11,10),Q(3,2),Q(2),Q(3),Q(7,2),Q(7)]){run(L,p,12);tests++}console.log({tests,example:run(2,Q(3),5)});
let pairs=0;
for(let l=2;l<=7;l++){
  let st=[1n];
  for(let j=0;j<l;j++){let w=Array(st.length+1).fill(0n);st.forEach((z,i)=>{w[i]-=BigInt(j)*z;w[i+1]+=z});st=w}
  const N=4*l+5;let parity=Array(N+1).fill(0);parity[0]=1;
  for(let h=0;h<l;h++){let w=Array(N+1).fill(0);for(let i=0;i<=N;i++)for(let u=2;i+u<=N;u*=2)w[i+u]^=parity[i];parity=w}
  for(let k=2*l;k<=N;k++){let R=Q(0);
    for(let m=2*l;m<=k;m+=2){let J=l+m-k;if(J<1)continue;let X=0n;
      for(let j=-l;j<=l;j++)X+=(j%2?-1n:1n)*bin(2*l,l+j)*BigInt(j)**BigInt(m);
      let C=Q(1);for(let i=0;i<m;i++)C=mul(C,Q(2*J-1-2*i,2*i+2));R=add(R,mul(C,Q(X*st[J])))}
    let V=mul(R,Q(4n**BigInt(k-l)));if(V[1]!==1n||V[0]<=0n||Number(V[0]%2n)!==parity[k])throw Error('parity');pairs++}}
console.log({pairs});
