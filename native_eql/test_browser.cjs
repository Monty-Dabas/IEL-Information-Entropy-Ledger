global.crypto=require("node:crypto").webcrypto;
const assert=require("node:assert/strict");
const {replay}=require("../docs/eql-explorer/replay.js");
const fixture=require("./local_receipts.json");
(async()=>{
  const c=await replay(fixture);assert.equal(c.claims,88n*10n**18n);assert.equal(c.i,3n);
  for(const modify of [s=>s.records[0].amount="1",s=>s.records[1].nonce="0",s=>s.records.pop(),s=>s.checkpoint.vaultBalance="0",s=>s.chainId=1]){
    const s=structuredClone(fixture);modify(s);await assert.rejects(replay(s));
  }
  console.log("PASS: browser replay plus five negative controls");
})().catch(e=>{console.error(e);process.exitCode=1});
