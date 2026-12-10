import unittest
from mbs_model import *
class Tests(unittest.TestCase):
 def test_reconciliation(self):
  for psa,shock in [*SCENARIOS.values(),(0,0),(5,0)]:
   rows=model(psa,shock); v=metrics(rows)
   self.assertAlmostEqual(v['principal'],P,places=5); self.assertAlmostEqual(rows[-1]['closing'],0,places=5)
   self.assertAlmostEqual(v['pv'],v['po']+v['io'],places=5); self.assertAlmostEqual(v['pv'],sum(v['tranche_pv']),places=5)
   for x in rows:
    self.assertGreaterEqual(x['closing'],0); self.assertAlmostEqual(sum(t[0] for t in x['tranches']),x['principal'],places=5); self.assertAlmostEqual(sum(t[1] for t in x['tranches']),x['interest'],places=5)
 def test_no_prepayment(self):
  self.assertTrue(all(x['prepaid']==0 for x in model(0)))
 def test_wal(self):
  self.assertLess(metrics(model(2))['wal'],metrics(model(1.2))['wal'])
 def test_discount(self):
  self.assertGreater(metrics(model(1.5,-.005))['pv'],metrics(model(1.5,.005))['pv'])
if __name__=='__main__': unittest.main()
