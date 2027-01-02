import unittest
from copy import deepcopy
from covariant.knowledge_receipt import evaluate,replay

class KnowledgeReceiptTest(unittest.TestCase):
    def test_replay(self):
        event={"index_sha256":"a"*64,"observation_sha256":"b"*64,
               "receipt_sha256":"c"*64,"origin":"peer","event":"one"}
        cert=evaluate([event,event])
        self.assertEqual(len(cert["records"]),1)
        self.assertEqual(replay(cert,cert["head"]),cert)
        with self.assertRaises(ValueError):
            evaluate([event,dict(event,receipt_sha256="d"*64)])
        with self.assertRaises(ValueError):
            replay(cert,"0"*64)
        changed=deepcopy(cert)
        changed["records"][0]["tau"]["payload"]["evidence"]["receipt_sha256"]="d"*64
        with self.assertRaises(ValueError):
            replay(changed,cert["head"])

if __name__=="__main__":
    unittest.main()
