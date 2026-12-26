function local(k){
 const n=k*2**k,pc=x=>{let c=0;while(x){x&=x-1;c++}return c};
 const U=(1<<n)-1,nb=Array(n).fill(0),tail=v=>Math.floor(v/k),head=v=>tail(v)^(1<<(v%k));
 for(let a=0;a<n;a++)for(let b=0;b<n;b++)if(pc(tail(a)^tail(b))<=1||head(a)===head(b))nb[a]|=1<<b;
 let tris=0,tets=0,good=new Set(),bad=[];
 for(let a=0;a<n;a++)for(let b=0;b<a;b++)for(let c=0;c<b;c++){
 let ab=nb[a]&nb[b]&nb[c];if(ab)tris++;
 for(let d=0;d<c;d++){let T=(1<<a)|(1<<b)|(1<<c)|(1<<d);if(ab&nb[d]){good.add(T);tets++}else bad.push(T)}}
 let rounds=[bad.length];while(bad.length){
 let next=[],add=[];for(let T of bad){let ok=false;for(let rem=U^T;rem&&!ok;rem&=rem-1){
 let z=rem&-rem;ok=true;for(let q=T;q;q&=q-1){if(!good.has((T^(q&-q))|z)){ok=false;break}}}if(ok)add.push(T);else next.push(T)}
 if(!add.length)throw Error('no filling');for(let T of add)good.add(T);bad=next;rounds.push(bad.length)}
 return [n,Math.min(...nb.map(pc)),Math.max(...nb.map(pc)),tris,tets,rounds]}
console.log(local(3));
