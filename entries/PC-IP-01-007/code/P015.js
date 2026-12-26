function templates(D,k){
 let ord=[];function ex(v){ord.push(v);if(v.length===k-1)return;for(let j=0;j<k;j++)if(!v.includes(j))ex([...v,j])}ex([]);
 let idx=new Map(ord.map((v,i)=>[v.join(),i])),sk=[];function pm(v){if(v.length===k){sk.push(ord.map(a=>idx.get(a.map(i=>v[i]).join())));return}for(let j=0;j<k;j++)if(!v.includes(j))pm([...v,j])}pm([]);
 let res=[];
 function walk(a,lo){if(a.length<D){for(let j=lo;j<ord.length;j++)walk([...a,j],j);return}let key=a.reduce((t,v)=>t*ord.length+v,0);
 for(let p of sk){let key2=a.map(v=>p[v]).sort((u,v)=>u-v).reduce((t,v)=>t*ord.length+v,0);if(key2<key)return}
 let cols=a.map(j=>ord[j]);let H=0;for(let o of cols)for(let j of o)H|=1<<j;if(H===(1<<k)-1)res.push(cols)}
 walk([],0);return res}
function model(cols,k){let n=cols.reduce((s,a)=>s+a.length,0)+1, A=[],b=[],rows=Array.from({length:k},()=>Array(n).fill(0)),ops=[],at=0;
 for(let o of cols){let arr=[{mask:0,drop:0}];for(let j=0;j<o.length;j++){let a=Array.from({length:o.length-j},(_,t)=>at+j+t);for(let l of a)rows[o[j]][l]=-1;arr.push({mask:arr.at(-1).mask|(1<<o[j]),drop:1<<o[j],a})}ops.push(arr);at+=o.length}
 for(let row of rows){row[n-1]=1;A.push(row);b.push(0)}
 let full=(1<<k)-1;
 function go(S,mask,j){if(j<ops.length){for(let v of ops[j])go([...S,v],mask|v.mask,j+1);return}if(mask!==full)return;
 let row=Array(n).fill(0),h=0;
 for(let i=0;i<S.length;i++)if(S[i].mask){let other=0;for(let m=0;m<S.length;m++)if(m!==i)other|=S[m].mask;
 if(other&S[i].drop)return;for(let p of S[i].a)row[p]=1;h++}A.push(row);b.push(h)}
 go([],0,0);return {A,b,n}}
function certify(M,U,V){let {A,b,n}=M,m=A.length,t=A.map((a,i)=>[...a,b[i]?V*b[i]-U:0].map(BigInt)),obj=Array(n+1).fill(0n);obj[n-1]=-1n;t.push(obj);
 let base=Array.from({length:m},(_,i)=>n+i),N=Array.from({length:n},(_,i)=>i),D=1n;
 if(t.slice(0,m).some(a=>a[n]<0n))throw Error('initial slack');
 for(;;){let j=-1;for(let v=0;v<n;v++)if(t[m][v]<0n&&(j<0||N[v]<N[j]))j=v;if(j<0)break;
 let i=-1;for(let v=0;v<m;v++)if(t[v][j]>0n){if(i<0)i=v;else{let a=t[v][n]*t[i][j]-t[i][n]*t[v][j];if(a<0n||a===0n&&base[v]<base[i])i=v}}if(i<0)throw Error('unbounded');
 let p=t[i][j];for(let h=0;h<=m;h++)if(h!==i){let w=t[h][j];for(let l=0;l<=n;l++)if(l!==j){let a=t[h][l]*p-w*t[i][l];if(a%D)throw Error('inexact');t[h][l]=a/D}t[h][j]=-w}t[i][j]=D;D=p;[base[i],N[j]]=[N[j],base[i]]}
 let y=Array(m).fill(0n);for(let l=0;l<n;l++)if(N[l]>=n)y[N[l]-n]=t[m][l];
 if(y.some(v=>v<0n))throw Error('negative dual');for(let j=0;j<n;j++)if(A.reduce((s,a,i)=>s+y[i]*BigInt(a[j]),0n)<(j===n-1?D:0n))throw Error('dual column');
 let upper=y.reduce((s,v,i)=>s+v*BigInt(b[i]?V*b[i]-U:0),0n);if(upper>BigInt(V)*D||upper!==t[m][n])throw Error('bound');return upper===BigInt(V)*D}
function audit(k,U,V){let T=templates(4,k),hit=0;for(let c of T)hit+=Number(certify(model(c,k),U,V));return [T.length,hit]}
function lower(W,V,U,T){if(W.some(r=>r.some(x=>x<0)||r.reduce((a,b)=>a+b,0)!==V))throw Error('probability');let d=W[0].length,best=Infinity;function f(a){let j=a.length;if(j<W.length){for(let i=0;i<d;i++)if(W[j][i]>0)f([...a,i]);return}let c=0;for(let i=0;i<d;i++){let v=W.flatMap((r,j)=>a[j]===i?[r[i]]:[]);if(v.length)c+=V-Math.min(...v)}best=Math.min(best,c)}f([]);if(T*best!==V*U)throw Error('primal');return best}
const cases=[
[4,3,5,4,4,[[2,2,0,0],[1,1,1,1],[0,0,2,2]]],
[4,4,17,12,48,[[24,24,0,0],[22,0,22,4],[7,6,4,31],[0,21,21,6]]],
[5,3,37,26,26,[[12,12,2,0,0],[2,2,16,3,3],[0,0,0,13,13]]],
[6,3,37,24,48,[[16,16,16,0,0,0],[1,1,1,33,6,6],[0,0,0,6,21,21]]],
[7,3,5,3,6,[[3,3,0,0,0,0,0],[0,0,3,3,0,0,0],[0,0,0,0,2,2,2]]],
[8,3,11,6,6,[[3,3,0,0,0,0,0,0],[0,0,2,2,2,0,0,0],[0,0,0,0,0,2,2,2]]]];
let reports=[];for(let [d,k,u,v,w,W] of cases){lower(W,w,u,v);let A=templates(d,k),hit=0;for(let t of A)hit+=Number(certify(model(t,k),u,v));reports.push([d,k,A.length,hit])}
console.log(reports);
