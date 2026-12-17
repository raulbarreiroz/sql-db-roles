import sqlite3
import unittest
from reconcile import reconcile
class ReconciliationTests(unittest.TestCase):
    def setUp(self):
        self.conn = sqlite3.connect(":memory:")
        self.addCleanup(self.conn.close)
        for table in ("source","target"):
            self.conn.execute(f"CREATE TABLE {table}(id INTEGER PRIMARY KEY, amount INTEGER)")
    def test_equal_counts_can_hide_errors(self):
        self.conn.executemany("INSERT INTO source VALUES(?,?)", [(1,10),(2,None),(3,30)])
        self.conn.executemany("INSERT INTO target VALUES(?,?)", [(1,11),(2,None),(4,30)])
        self.assertEqual(reconcile(self.conn),[(1,"mismatch"),(3,"missing"),(4,"extra")])
    def test_matching_nulls(self):
        for table in ("source","target"):
            self.conn.execute(f"INSERT INTO {table} VALUES(1,NULL)")
        self.assertEqual(reconcile(self.conn),[])
if __name__ == "__main__":
    unittest.main()
