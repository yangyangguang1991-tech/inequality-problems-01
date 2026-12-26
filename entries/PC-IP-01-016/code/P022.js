function sample(n,k,T){let H=(n+1)**2,count=0,by=[0,0];function go(a,left){if(a.length===n){if(left)return;let ord=a.map((v,i)=>[v,i]).sort((x,y)=>y[0]-x[0]).map(x=>x[1]),big=a.filter(x=>H*x>(H-1)*T).length;
if(big<k){let S=new Set(ord.slice(0,k-1));for(let i=0;i<n;i++){let B=S.has(i)?k:0;let val=(k-1)*H*a[i];if(val<T*B||val>T*(B+(k-1)*(H-1)))throw Error('large')}
by[0]++}else{let S=new Set(ord.slice(0,k));for(let i=0;i<n;i++){let B=S.has(i)?H-k:0;if(H*a[i]<T*B||H*a[i]>T*(B+k))throw Error('small')}by[1]++}count++;return}
for(let t=Math.max(0,left-(n-1-a.length)*T);t<=Math.min(left,T);t++)go([...a,t],left-t)}
go([],k*T);return [n,k,T,count,by]}
console.log([[5,2,12],[6,2,8],[6,3,8],[7,2,6]].map(x=>sample(...x)));
