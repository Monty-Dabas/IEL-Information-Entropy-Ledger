global.crypto=require("node:crypto").webcrypto;
const assert=require("node:assert/strict");
const {replay}=require("../docs/eql-explorer/replay.js");
const s=require("./ciel_tx_fixture.json");
(async()=>{const a=await replay(s);assert.equal(a.claims,88n*10n**18n);assert.equal(a.v2,true);
for(const edit of [x=>x.records[1].ciel.senderBefore="1",x=>x.records[1].ciel.sourceEvidence="0x"+"33".repeat(32),x=>x.records[1].nonce="0",x=>x.records.pop(),x=>x.checkpoint.vaultBalance="0"]){const y=structuredClone(s);edit(y);await assert.rejects(replay(y))}
console.log("PASS: v0.7 browser replay and 5 refusals")})().catch(e=>{console.error(e);process.exitCode=1});
