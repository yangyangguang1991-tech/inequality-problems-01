function chamber5(){
 const sum=(a,b)=>a.reduce((v,t,i)=>v+t*b[i],0), g=(a,b)=>b?g(b,a%b):Math.abs(a);
 const ds=[],idxs=[0,1,2,3];function perm(p,r){if(!r.length){let k=0;for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)k+=p[i]>p[j];ds.push([p,k%2?-1:1]);return}for(let j of r)perm([...p,j],r.filter(q=>q!==j))}perm([],idxs);
 const det=a=>ds.reduce((z,[p,q])=>z+q*a[0][p[0]]*a[1][p[1]]*a[2][p[2]]*a[3][p[3]],0);
 let h=[];for(let m=0;m<8;m++)for(let k=-2;k<=2;k++)h.push([1,...[0,1,2].map(i=>1-2*(m>>i&1)),-k]);
 let all=[...h,[1,0,0,0,-1],[1,-1,0,0,0],[0,1,-1,0,0],[0,0,1,-1,0],[0,0,0,1,0]],vs=new Map();
 for(let a=0;a<all.length;a++)for(let b=0;b<a;b++)for(let c=0;c<b;c++)for(let d=0;d<c;d++){
 let A=[a,b,c,d].map(i=>all[i]),D=det(A);if(!D)continue;
 let X=idxs.map(j=>det(A.map(r=>idxs.map(i=>i===j?-r[4]:r[i]))));X.push(D);if(D<0)X=X.map(x=>-x);
 if(X[0]>X[4]||X[0]<X[1]||X[1]<X[2]||X[2]<X[3]||X[3]<0)continue;
 let gcd=X.reduce(g,0);X=X.map(v=>v/gcd);vs.set(X.join(),X)}
 let cells=[[...vs.values()]];for(let h0 of h){let tmp=[];for(let V of cells){let plus=V.filter(v=>sum(h0,v)>=0),minus=V.filter(v=>sum(h0,v)<=0);
 if(plus.length<V.length&&minus.length<V.length)tmp.push(plus,minus);else tmp.push(V)}cells=tmp}
 let hist={},repr=[];const signs=Array.from({length:32},(_,m)=>Array.from({length:5},(_,i)=>1-2*(m>>i&1)));
 for(let V of cells){let v=Array(5).fill(0);for(let x of V)for(let i=0;i<5;i++)v[i]+=x[i];let A=[v[4],...v.slice(0,4)],f=signs.map(x=>sum(x,A)),n=0;for(let m=0;m<32;m++)for(let i=0;i<5;i++)n+=f[m]>A[0]&&f[m^(1<<i)]>0;repr.push(A);hist[n]=(hist[n]||0)+1}
 return repr}

function ds(d,K,C){
 let m=d*(1<<d), adj=Array.from({length:m},()=>[]), pop=x=>{let n=0;while(x){x&=x-1;n++}return n},full=(1<<d)-1;
 let keep=Array.from({length:m},(_,v)=>{if(!C)return true;let s=Math.floor(v/d),f=C.reduce((a,x,j)=>a+x*(1-2*(s>>j&1)),0);return f<=C[0]||f-2*C[v%d]*(1-2*(s>>(v%d)&1))<=0});for(let v=0;v<m;v++)for(let u=0;u<v;u++){if(!keep[v]||!keep[u])continue;let i=v%d,j=u%d,agree=full^(Math.floor(v/d)^Math.floor(u/d));
 if(pop(agree)<=1||(i!==j&&agree===((1<<i)|(1<<j)))){adj[v].push(u);adj[u].push(v)}}
 let col=new Int8Array(m).fill(-1),seen=new Uint8Array(m),nodes=0,bc=[0,1,1,2,1,2,2,3,1,2,2,3,2,3,3,4];
 for(let i=0;i<m;i++)if(!keep[i])col[i]=0;let size=keep.filter(Boolean).length;function run(h,used){nodes++;if(h===size)return true;let v=-1,b=-1,deg=-1;
 for(let i=0;i<m;i++)if(col[i]<0){let c=pop(seen[i]);if(c===K)return false;if(c>b||c===b&&adj[i].length>deg){b=c;deg=adj[i].length;v=i}}
 for(let k=0;k<Math.min(used+1,K);k++){let flag=1<<k;if(seen[v]&flag)continue;let ch=[];col[v]=k;for(let j of adj[v])if(col[j]<0&&!(seen[j]&flag)){ch.push(j);seen[j]|=flag}
 if(run(h+1,Math.max(used,k+1)))return true;for(let j of ch)seen[j]^=flag;col[v]=-1}return false}
 return [d,run(0,0),nodes]}

let four=ds(4,5),five=chamber5().map(c=>ds(5,4,c));if(four[1]||five.some(x=>x[1]))throw Error('coloring');console.log(four,five.length,five.reduce((a,x)=>a+x[2],0),Math.max(...five.map(x=>x[2])));
