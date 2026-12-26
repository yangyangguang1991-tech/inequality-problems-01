function ds(d){
 let m=d*(1<<d), adj=Array.from({length:m},()=>[]), pop=x=>{let n=0;while(x){x&=x-1;n++}return n},full=(1<<d)-1;
 for(let v=0;v<m;v++)for(let u=0;u<v;u++){let i=v%d,j=u%d,agree=full^(Math.floor(v/d)^Math.floor(u/d));
 if(pop(agree)<=1||(i!==j&&agree===((1<<i)|(1<<j)))){adj[v].push(u);adj[u].push(v)}}
 let col=new Int8Array(m).fill(-1),seen=new Uint8Array(m),nodes=0,bc=[0,1,1,2,1,2,2,3,1,2,2,3,2,3,3,4];
 function run(h,used){nodes++;if(h===m)return true;let v=-1,b=-1,deg=-1;
 for(let i=0;i<m;i++)if(col[i]<0){let c=bc[seen[i]];if(c===4)return false;if(c>b||c===b&&adj[i].length>deg){b=c;deg=adj[i].length;v=i}}
 for(let k=0;k<Math.min(used+1,4);k++){let flag=1<<k;if(seen[v]&flag)continue;let ch=[];col[v]=k;for(let j of adj[v])if(col[j]<0&&!(seen[j]&flag)){ch.push(j);seen[j]|=flag}
 if(run(h+1,Math.max(used,k+1)))return true;for(let j of ch)seen[j]^=flag;col[v]=-1}return false}
 return [d,run(0,0),nodes]}
console.log([3,4,5].map(ds));
