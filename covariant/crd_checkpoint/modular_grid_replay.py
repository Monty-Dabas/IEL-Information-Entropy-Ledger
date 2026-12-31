"""Offline exact modular telemetry audit; never a ledger acceptance decision."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json
from recognition_spectral.grid import compile_pair

HERE=Path(__file__).resolve().parent
SOURCE=HERE.parents[1]/"covariant/examples/applications/adaptive_certificate.json"
PIN="f712bf901a9b710f74de257e754d9abdbcd380fc612fee8b23586a1a5e0fff2f"


def require(ok,msg):
    if not ok:
        raise ValueError(msg)


def build():
    raw=SOURCE.read_bytes()
    require(sha256(raw).hexdigest()==PIN,"source mismatch")
    records=json.loads(raw)["records"]
    v=tuple(r["adaptive_reductions"]-r["exhaustive_reductions"] for r in records)
    require(len(v)==127,"frozen record count")
    p=compile_pair(range(127),63,65)
    b=p.observe(v)
    ref={(side,r):sum(v[i] for i in range(r,len(v),m))
         for side,m in enumerate(p.moduli) for r in range(m)}
    require(ref==b,"independent batch sums")
    require(p.injective and p.recover(p.decode(p.encode(b)))==v,"exact record-index telemetry reconstruction")
    c=p.certify(b)
    require(sum(x*x for x in v)<=c["coefficient_energy_upper"],"absolute bound")
    rev=p.observe(v[::-1])
    require(rev!=b and sum(v)==sum(v[::-1]),"ordered telemetry control")
    # Only the declared metric is recoverable: records with the same numeric
    # metrics but different identifiers are not distinguished by this audit.
    copied=[dict(r) for r in records]
    copied[0]["id"]="different-id"
    require(tuple(r["adaptive_reductions"]-r["exhaustive_reductions"] for r in copied)==v
            and copied!=records,"record identity negative control")
    return {"status":"PASS","source_sha256":PIN,"records":len(records),"grid":p.moduli,
            "rank":p.rank,"minimum_channels":p.rank,"occupied_bins":len(p.vertices),
            "matched_direct_values":len(v),"signed_total":str(c["dc"]),
            "coefficient_energy":str(sum(x*x for x in v)),"coefficient_energy_upper":str(c["coefficient_energy_upper"]),
            "inverse_energy_factor":p.inverse_energy_factor,"changed_record_id_invisible":True,
            "authorization":False,"limits":"Exact reduction-count telemetry only; not ledger identity, authorization, consensus, balances, transactions or physical energy."}


if __name__=="__main__":
    import sys
    out=json.dumps(build(),indent=2,sort_keys=True)+"\n"
    if "--verify" in sys.argv:
        require(out==(HERE/"MODULAR_GRID_CERTIFICATE.json").read_text(),"receipt mismatch")
    print(out,end="")
