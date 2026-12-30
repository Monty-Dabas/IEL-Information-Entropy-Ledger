"use strict";
const ZERO="0x"+"00".repeat(32), MAX=(1n<<256n)-1n;
const check=(ok,msg)=>{if(!ok)throw Error(msg)};
const uint=x=>{check(typeof x==="string"&&/^(0|[1-9][0-9]{0,77})$/.test(x),"Noncanonical integer");const v=BigInt(x);check(v<=MAX,"Overflow");return v};
const hex=(x,n)=>{check(typeof x==="string"&&new RegExp("^0x[0-9a-f]{"+n*2+"}$").test(x),"Invalid hex");return x.slice(2)};
const addr=x=>{let h=hex(x,20);check(!/^0+$/.test(h),"Zero address");return h};
const aw=x=>addr(x).padStart(64,"0");
const word=x=>x.toString(16).padStart(64,"0");
const decode=h=>Uint8Array.from(h.match(/../g).map(x=>parseInt(x,16)));
async function digest(bytes){return Array.from(new Uint8Array(await crypto.subtle.digest("SHA-256",bytes)),x=>x.toString(16).padStart(2,"0")).join("")}
function sqrt(x){if(x<2n)return x;let a=x,b=(a+1n)/2n;while(b<a){a=b;b=(a+x/a)/2n}return a}
async function replay(s){
 const chain=s.chainId;check(chain===31337||chain===11155111,"Not test chain");check(s.mode===(chain===31337?"local-hardhat-synthetic":"sepolia-finalized-rpc-snapshot"),"Mode mismatch");addr(s.settlement);addr(s.asset);
 const domain=await digest(new TextEncoder().encode("IEL-EQL-SETTLEMENT-v1"));let h=ZERO,claims=0n,E=0n,i=0n;const balances=new Map(),nonces=new Map(),seen=new Set();
 for(const r of s.records){i++;let a=r.actor,b=r.recipient;addr(a);addr(b);const kind=r.kind,amt=uint(r.amount),nonce=uint(r.nonce);const ev=hex(r.evidence,32);hex(r.tx,32);uint(r.block);uint(r.logIndex);
 check(!seen.has(r.tx+":"+r.logIndex),"Duplicate receipt");seen.add(r.tx+":"+r.logIndex);
 check([1,2,3].includes(kind)&&amt>0n&&!/^0+$/.test(ev)&&uint(r.index)===i&&r.previous===h,"Receipt invalid");
 check(nonce===(nonces.get(a)||0n),"Stale nonce");nonces.set(a,nonce+1n);
 if(kind===1){check(a===b,"Deposit recipient mismatch");balances.set(a,(balances.get(a)||0n)+amt);claims+=amt}
 else {check((balances.get(a)||0n)>=amt,"Overspend");balances.set(a,balances.get(a)-amt);if(kind===2){check(a!==b&&b!==s.settlement,"Invalid recipient");balances.set(b,(balances.get(b)||0n)+amt)}else{check(a===b,"Withdrawal recipient mismatch");claims-=amt}}
 E+=1n+sqrt(amt);check(claims===uint(r.claims)&&E===uint(r.entropy),"State mismatch");h="0x"+await digest(decode(domain+word(BigInt(chain))+aw(s.settlement)+word(i)+hex(h,32)+word(BigInt(kind))+aw(a)+aw(b)+word(amt)+word(nonce)+ev+word(claims)+word(E)));check(h===r.head,"Receipt hash mismatch");
 }
 const c=s.checkpoint;check(c.head===h&&uint(c.sequence)===i&&uint(c.claims)===claims&&uint(c.vaultBalance)>=claims,"Checkpoint mismatch or underbacked");check([...balances.values()].reduce((a,b)=>a+b,0n)===claims,"Conservation mismatch");return {balances,claims,E,i,h};
}
if(typeof module!=="undefined")module.exports={replay};
