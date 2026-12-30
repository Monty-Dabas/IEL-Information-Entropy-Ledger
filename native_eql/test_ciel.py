import copy,json,unittest
from pathlib import Path
from native_eql.ciel_policy import certificate,template,evaluate_packet
from native_eql.ciel_transaction import replay
ROOT=Path(__file__).parent
class Ciel(unittest.TestCase):
    def test_frozen_policy(self):self.assertEqual(certificate(),json.loads((ROOT/"ciel_certificate.json").read_text()))
    def test_packet_exact_gate(self):
        self.assertEqual(evaluate_packet(template())["interval"],[380,420])
    def test_tx_cert(self):
        self.assertEqual(replay(json.loads((ROOT/"ciel_tx_fixture.json").read_text())),json.loads((ROOT/"ciel_tx_certificate.json").read_text()))
    def test_tx_refusals(self):
        s=json.loads((ROOT/"ciel_tx_fixture.json").read_text())
        for patch in [lambda x:x["records"][1]["ciel"].update(senderBefore="1"),lambda x:x["records"][1]["ciel"].update(sourceEvidence="0x"+"33"*32),lambda x:x["records"][1].update(nonce="0"),lambda x:x["records"].pop(),lambda x:x["checkpoint"].update(vaultBalance="0")]:
            with self.subTest(patch=patch):
                y=copy.deepcopy(s);patch(y)
                with self.assertRaises(ValueError):replay(y)
if __name__=="__main__":unittest.main()
