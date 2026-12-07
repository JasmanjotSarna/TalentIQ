import unittest
from src.etl import transform
from src.kpi import calculate

class PipelineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.df, cls.profile = transform()
    def test_data_shape_and_uniqueness(self):
        self.assertEqual(len(self.df),1470); self.assertEqual(self.df.EmployeeNumber.nunique(),1470); self.assertEqual(self.df.isna().sum().sum(),0)
    def test_attrition_reconciliation(self):
        k=calculate(self.df); self.assertEqual(k['attrition_count'],237); self.assertEqual(k['retained_employees'],1233); self.assertAlmostEqual(k['attrition_rate'],237/1470)
    def test_derived_groups(self):
        self.assertTrue(self.df.AgeGroup.notna().all()); self.assertTrue(self.df.SalaryBand.notna().all()); self.assertTrue(self.df.TenureGroup.notna().all())

if __name__=='__main__': unittest.main()
