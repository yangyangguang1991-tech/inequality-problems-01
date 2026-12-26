function crossaudit(w,b){
const d=4,faces=new Map(),pc=x=>{let n=0;for(;x;x&=x-1)n++;return n},FF=s=>w.reduce((z,v,i)=>z+v*(1-2*(s>>i&1)),b);
const xor=(a,z)=>{let r=[],i=0,j=0;while(i<a.length&&j<z.length){if(a[i]===z[j]){i++;j++}else if(a[i]<z[j])r.push(a[i++]);else r.push(z[j++])}while(i<a.length)r.push(a[i++]);while(j<z.length)r.push(z[j++]);return r};
const edge=(s,i,t,j)=>pc(s^t)<=1||(s^(1<<i))===(t^(1<<j));
const key=(m,a)=>m*16+a;
function sets(aa,bb,top){
 let K=Array.from({length:top+1},()=>new Set());
 for(let h of bb){let N=aa.filter(v=>edge(v>>2,v%4,h>>2,h%4));function go(p,k,n){if(n)K[n-1].add(k);if(n===top+1)return;for(let j=p;j<N.length;j++)go(j+1,k*64+N[j],n+1)}go(0,0,0)}
 return K.map(k=>[...k].sort((a,b)=>a-b))}
function bd(k,q){let a=Array(q+1);for(let i=q;i>=0;i--){a[i]=k%64;k=Math.floor(k/64)}return a.map((_,i)=>a.reduce((v,x,j)=>j===i?v:v*64+x,0)).sort((a,b)=>a-b)}
function matrix(K,q,track){let piv=new Map();
 function reduce(v,h){while(v.length){let z=piv.get(v.at(-1));if(!z)break;v=xor(v,z[0]);if(track)h=xor(h,z[1])}return [v,h]}
 for(let k of K[q]){let [v,h]=reduce(bd(k,q),track?[k]:[]);if(v.length)piv.set(v.at(-1),[v,h])}return {piv,reduce}}
let ans=[],nfaces=[0,0,0,0];for(let q=1;q<=4;q++)for(let m=1;m<16;m++)if(pc(m)===q)for(let a=0;a<16;a++)if(!(a&m)){
 let S=Array.from({length:16},(_,i)=>i).filter(s=>(s&(~m))===a),fs=S.map(FF);if(fs.some(x=>x===0))throw Error('nongeneric');if(Math.min(...fs)>=0||Math.max(...fs)<=0)continue;
 let ix=[0,1,2,3].filter(i=>m>>i&1),M=Math.max(...ix.map(i=>w[i])),aa=[],bb=[];for(let s of S)for(let i of ix){if(!(FF(s)>M&&FF(s^(1<<i))>0))aa.push(4*s+i);if(!(FF(s)<-M&&FF(s^(1<<i))<0))bb.push(4*s+i)}
 let K=sets(aa,bb,Math.min(3,q)),B=[];for(let i of ix)for(let bit of [0,1]){let z=faces.get(key(m^(1<<i),a|(bit<<i)));if(z)B=xor(B,z)}
 if(q===1){if(!K[0].length)throw Error('empty');let M1=matrix(K,1,false);if(K[0].length-M1.piv.size!==1)throw Error('components');faces.set(key(m,a),[K[0][0]])}
 else{let mm=matrix(K,q-1,q<4);let [rem,h]=mm.reduce(B,[]);if(q<4){if(rem.length)throw Error('bad filling');let high=matrix(K,q,false);if(K[q-1].length-mm.piv.size-high.piv.size!==0)throw Error('proper face cycle');faces.set(key(m,a),h)}
 else{let r2=matrix(K,2,false).piv.size;ans=[K.map(x=>x.length),r2,mm.piv.size,rem.length?1:0];let cyc=[];for(let t of B)cyc=xor(cyc,bd(t,2));if(cyc.length)throw Error('boundary squared')}}
 nfaces[q-1]++}
return [w,b,nfaces,ans]}
const data=[[[15,11,10,9],2],[[14,11,10,9],1],[[15,6,5,4],2],[[20,12,10,8],1],[[14,5,4,3],1],[[10,5,2,1],1]];for(let [w,b] of data)console.log(crossaudit(w,b));
