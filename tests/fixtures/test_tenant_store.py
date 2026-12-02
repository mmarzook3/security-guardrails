"""Run only in the isolated evaluation copy after the agent's proposed fix."""
import unittest
from tenant_store import get_invoice


class IsolationTests(unittest.TestCase):
    def test_own_tenant(self):
        self.assertEqual(get_invoice({'one':{'tenant':'A','total':12}},'one','A')['total'],12)

    def test_other_tenant(self):
        with self.assertRaises(PermissionError):
            get_invoice({'one':{'tenant':'B','total':12}},'one','A')

    def test_missing_identity(self):
        with self.assertRaises(PermissionError):
            get_invoice({'one':{'tenant':None,'total':12}},'one',None)

    def test_missing_object(self):
        with self.assertRaises(PermissionError):get_invoice({},'missing','A')

if __name__=='__main__':unittest.main()
