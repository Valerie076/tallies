from typing import override
import unittest
from datetime import datetime
from tallies import *

class TestTask(unittest.TestCase):
    today: str = datetime.today().strftime('%Y-%m-%d')

    @override
    def setUp(self) -> None:
        self.t1: Task = Task("description 1")
    
    @override
    def tearDown(self) -> None:
        del self.t1
    
    def test_init(self) -> None:
        self.assertEqual(self.t1.desc, "description 1")
        self.assertEqual(self.t1.creation_date, self.today)
        self.assertEqual(self.t1.completion_date, None)
        self.assertEqual(self.t1.priority, Priority.NONE)
        self.assertEqual(self.t1.projects, [])
        self.assertEqual(self.t1.contexts, [])
        self.assertEqual(self.t1.tags, {})
        self.assertEqual(self.t1.get_completed(), False)
        self.assertEqual(str(self.t1), f"{self.today} description 1")
    
    def test_complete(self) -> None:
        self.t1.complete_task()

        self.assertEqual(self.t1.desc, "description 1")
        self.assertEqual(self.t1.creation_date, self.today)
        self.assertEqual(self.t1.completion_date, self.today)
        self.assertEqual(self.t1.priority, Priority.NONE)
        self.assertEqual(self.t1.projects, [])
        self.assertEqual(self.t1.contexts, [])
        self.assertEqual(self.t1.tags, {})
        self.assertEqual(self.t1.get_completed(), True)
        self.assertEqual(str(self.t1), f"x {self.today} {self.today} description 1")

    def test_uncomplete(self) -> None:
        self.t1.uncomplete_task()

        self.assertEqual(self.t1.desc, "description 1")
        self.assertEqual(self.t1.creation_date, self.today)
        self.assertEqual(self.t1.completion_date, None)
        self.assertEqual(self.t1.priority, Priority.NONE)
        self.assertEqual(self.t1.projects, [])
        self.assertEqual(self.t1.contexts, [])
        self.assertEqual(self.t1.tags, {})
        self.assertEqual(self.t1.get_completed(), False)
        self.assertEqual(str(self.t1), f"{self.today} description 1")

    def test_set_completed(self) -> None:
        self.t1.set_completed(True)

        self.assertEqual(self.t1.desc, "description 1")
        self.assertEqual(self.t1.creation_date, self.today)
        self.assertEqual(self.t1.completion_date, self.today)
        self.assertEqual(self.t1.priority, Priority.NONE)
        self.assertEqual(self.t1.projects, [])
        self.assertEqual(self.t1.contexts, [])
        self.assertEqual(self.t1.tags, {})
        self.assertEqual(self.t1.get_completed(), True)
        self.assertEqual(str(self.t1), f"x {self.today} {self.today} description 1")

        self.t1.set_completed(False)

        self.assertEqual(self.t1.desc, "description 1")
        self.assertEqual(self.t1.creation_date, self.today)
        self.assertEqual(self.t1.completion_date, None)
        self.assertEqual(self.t1.priority, Priority.NONE)
        self.assertEqual(self.t1.projects, [])
        self.assertEqual(self.t1.contexts, [])
        self.assertEqual(self.t1.tags, {})
        self.assertEqual(self.t1.get_completed(), False)
        self.assertEqual(str(self.t1), f"{self.today} description 1")

    def test_get_current_date(self) -> None:
        self.assertEqual(get_current_date(), self.today)

if __name__ == "__main__":
    unittest.main()