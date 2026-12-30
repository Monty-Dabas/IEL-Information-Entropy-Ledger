import copy,json,unittest
from pathlib import Path
from native_eql.replay import replay
FIXTURE=Path(__file__).with_name("local_receipts.json")
class Replay(unittest.TestCase):
    def setUp(self): self.data=json.loads(FIXTURE.read_text())
    def invalid(self,fn):
        x=copy.deepcopy(self.data);fn(x)
        with self.assertRaises(ValueError):replay(x)
    def test_correct(self):
        r=replay(self.data);self.assertEqual(r["claims"],str(88*10**18));self.assertEqual(r["state"]["theta"],3);self.assertFalse(r["checkpoint_authenticated"])
    def test_duplicate(self):self.invalid(lambda x:x["records"].append(x["records"][1]))
    def test_overspend(self):self.invalid(lambda x:x["records"][1].update(amount=str(101*10**18)))
    def test_nonce(self):self.invalid(lambda x:x["records"][1].update(nonce="0"))
    def test_tamper(self):self.invalid(lambda x:x["records"][1].update(evidence="0x"+"ab"*32))
    def test_truncated(self):self.invalid(lambda x:x["records"].pop())
    def test_underbacked(self):self.invalid(lambda x:x["checkpoint"].update(vaultBalance="0"))
    def test_wrong_chain(self):self.invalid(lambda x:x.update(chainId=1))
    def test_fake_mode(self):self.invalid(lambda x:x.update(mode="sepolia-finalized-rpc-snapshot"))
    def test_bad_int(self):self.invalid(lambda x:x["records"][0].update(amount="01"))
    def test_wrong_domain(self):self.invalid(lambda x:x.update(settlement="0x"+"01"*20))
    def test_wrong_entropy(self):self.invalid(lambda x:x["records"][0].update(entropy="0"))
if __name__=="__main__":unittest.main()
