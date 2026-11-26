import unittest
from os_sim.scheduling import Process,fcfs,round_robin,summary
from os_sim.memory import allocate
from os_sim.deadlock import bankers_safety
from os_sim.storage import sstf,scan
class TestOSModules(unittest.TestCase):
    def test_fcfs_waiting(self):
        rows,_=fcfs([Process("A",0,5),Process("B",1,3)])
        self.assertEqual([r["waiting"] for r in rows],[0,4])
    def test_rr_quantum_validation(self):
        with self.assertRaises(ValueError): round_robin([Process("A",0,2)],0)
    def test_memory_best_fit(self):
        trace,_=allocate([100,500,200],[180],"best")
        self.assertEqual(trace[0]["block"],3)
    def test_memory_invalid(self):
        with self.assertRaises(ValueError): allocate([0],[2])
    def test_banker_safe(self):
        r=bankers_safety([3,3,2],[[0,1,0],[2,0,0],[3,0,2],[2,1,1],[0,0,2]],[[7,5,3],[3,2,2],[9,0,2],[2,2,2],[4,3,3]])
        self.assertTrue(r["safe"]); self.assertEqual(len(r["sequence"]),5)
    def test_sstf_total(self):
        self.assertEqual(sstf([10,20,30],15)["total_head_movement"],25)
    def test_scan_invalid_head(self):
        with self.assertRaises(ValueError): scan([10],200,200)
if __name__=="__main__": unittest.main()
