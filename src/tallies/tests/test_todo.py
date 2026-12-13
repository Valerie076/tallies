from typing import override
from shutil import copy2
import unittest
from tallies import *

class TestTodo(unittest.TestCase):
    @override
    def setUp(self) -> None:
        # Write correct file
        copy2("test-todo-template.txt", "test-todo.txt")
        self.todo: Todo = Todo("test-todo.txt")
    
    @override
    def tearDown(self) -> None:
        del self.todo
    
    def test_init(self) -> None:
        # Task 1
        self.assertEqual(self.todo.tasks[0].desc, "task 1")
        self.assertEqual(self.todo.tasks[1].desc, "task 2")
        self.assertEqual(self.todo.tasks[2].desc, "task 3")
        self.assertEqual(self.todo.tasks[3].desc, "task 4")
        self.assertEqual(self.todo.tasks[4].desc, "task 5")
        self.assertEqual(self.todo.tasks[5].desc, "task 6")
        self.assertEqual(self.todo.tasks[6].desc, "task 7")

        self.assertEqual(self.todo.tasks[0].creation_date, "2026-09-17")
        self.assertEqual(self.todo.tasks[1].creation_date, "2026-09-18")
        self.assertEqual(self.todo.tasks[2].creation_date, "2026-09-19")
        self.assertEqual(self.todo.tasks[3].creation_date, "2026-09-20")
        self.assertEqual(self.todo.tasks[4].creation_date, "2026-10-21")
        self.assertEqual(self.todo.tasks[5].creation_date, "2026-10-22")
        self.assertEqual(self.todo.tasks[6].creation_date, "2025-07-23")
        
        self.assertEqual(self.todo.tasks[0].completion_date, None)
        self.assertEqual(self.todo.tasks[1].completion_date, None)
        self.assertEqual(self.todo.tasks[2].completion_date, None)
        self.assertEqual(self.todo.tasks[3].completion_date, "2026-11-14")
        self.assertEqual(self.todo.tasks[4].completion_date, "2026-11-15")
        self.assertEqual(self.todo.tasks[5].completion_date, "2026-01-14")
        self.assertEqual(self.todo.tasks[6].completion_date, "2020-11-14")
        
        self.assertEqual(self.todo.tasks[0].priority, Priority.NONE)
        self.assertEqual(self.todo.tasks[1].priority, Priority.B)
        self.assertEqual(self.todo.tasks[2].priority, Priority.C)
        self.assertEqual(self.todo.tasks[3].priority, Priority.NONE)
        self.assertEqual(self.todo.tasks[4].priority, Priority.A)
        self.assertEqual(self.todo.tasks[5].priority, Priority.B)
        self.assertEqual(self.todo.tasks[6].priority, Priority.NONE)
        
        self.assertEqual(self.todo.tasks[0].projects, ["project1"])
        self.assertEqual(self.todo.tasks[1].projects, [])
        self.assertEqual(self.todo.tasks[2].projects, ["project2"])
        self.assertEqual(self.todo.tasks[3].projects, ["project1", "project2"])
        self.assertEqual(self.todo.tasks[4].projects, ["project1", "project2"])
        self.assertEqual(self.todo.tasks[5].projects, ["project1", "project2"])
        self.assertEqual(self.todo.tasks[6].projects, ["project1", "project2"])

        self.assertEqual(self.todo.tasks[0].contexts, ["context1"])
        self.assertEqual(self.todo.tasks[1].contexts, ["context1"])
        self.assertEqual(self.todo.tasks[2].contexts, [])
        self.assertEqual(self.todo.tasks[3].contexts, [])
        self.assertEqual(self.todo.tasks[4].contexts, ["context1"])
        self.assertEqual(self.todo.tasks[5].contexts, ["context1", "context2"])
        self.assertEqual(self.todo.tasks[6].contexts, ["context1", "context2"])

        self.assertEqual(self.todo.tasks[0].tags, {})
        self.assertEqual(self.todo.tasks[1].tags, {})
        self.assertEqual(self.todo.tasks[2].tags, {})
        self.assertEqual(self.todo.tasks[3].tags, {})
        self.assertEqual(self.todo.tasks[4].tags, {})
        self.assertEqual(self.todo.tasks[5].tags, {})
        self.assertEqual(self.todo.tasks[6].tags, {"custom1": "val1", "custom2": "val2"})

        self.assertEqual(self.todo.tasks[0].get_completed(), False)
        self.assertEqual(self.todo.tasks[1].get_completed(), False)
        self.assertEqual(self.todo.tasks[2].get_completed(), False)
        self.assertEqual(self.todo.tasks[3].get_completed(), True)
        self.assertEqual(self.todo.tasks[4].get_completed(), True)
        self.assertEqual(self.todo.tasks[5].get_completed(), True)
        self.assertEqual(self.todo.tasks[6].get_completed(), True)

        self.assertEqual(str(self.todo.tasks[0]), "2026-09-17 task 1 +project1 @context1")
        self.assertEqual(str(self.todo.tasks[1]), "(B) 2026-09-18 task 2 @context1")
        self.assertEqual(str(self.todo.tasks[2]), "(C) 2026-09-19 task 3 +project2")
        self.assertEqual(str(self.todo.tasks[3]), "x 2026-11-14 2026-09-20 task 4 +project1 +project2")
        self.assertEqual(str(self.todo.tasks[4]), "x (A) 2026-11-15 2026-10-21 task 5 +project1 +project2 @context1")
        self.assertEqual(str(self.todo.tasks[5]), "x (B) 2026-01-14 2026-10-22 task 6 +project1 +project2 @context1 @context2")
        self.assertEqual(str(self.todo.tasks[6]), "x 2020-11-14 2025-07-23 task 7 +project1 +project2 @context1 @context2 custom1:val1 custom2:val2")

    def test_add_task(self) -> None:
        new_task: Task = Task("new description", "2000-01-01", "2000-01-02",Priority.Z, ["newproject"], ["newcontext"], {"newtag":"newval"}, True)
        self.todo.add_task(new_task)

        self.assertEqual(self.todo.tasks[7].desc, "new description")
        self.assertEqual(self.todo.tasks[7].creation_date, "2000-01-01")
        self.assertEqual(self.todo.tasks[7].completion_date, "2000-01-02")
        self.assertEqual(self.todo.tasks[7].priority, Priority.Z)
        self.assertEqual(self.todo.tasks[7].projects, ["newproject"])
        self.assertEqual(self.todo.tasks[7].contexts, ["newcontext"])
        self.assertEqual(self.todo.tasks[7].tags, {"newtag": "newval"})
        self.assertEqual(self.todo.tasks[7].get_completed(), True)
        self.assertEqual(str(self.todo.tasks[7]), f"x (Z) 2000-01-02 2000-01-01 new description +newproject @newcontext newtag:newval")

    def test_create_task(self) -> None:
        self.todo.create_task("new description 2", "2000-02-01", "2000-02-02",Priority.Y, ["newproject2"], ["newcontext2"], {"newtag2":"newval2"}, True)
            
        self.assertEqual(self.todo.tasks[7].desc, "new description 2")
        self.assertEqual(self.todo.tasks[7].creation_date, "2000-02-01")
        self.assertEqual(self.todo.tasks[7].completion_date, "2000-02-02")
        self.assertEqual(self.todo.tasks[7].priority, Priority.Y)
        self.assertEqual(self.todo.tasks[7].projects, ["newproject2"])
        self.assertEqual(self.todo.tasks[7].contexts, ["newcontext2"])
        self.assertEqual(self.todo.tasks[7].tags, {"newtag2": "newval2"})
        self.assertEqual(self.todo.tasks[7].get_completed(), True)
        self.assertEqual(str(self.todo.tasks[7]), f"x (Y) 2000-02-02 2000-02-01 new description 2 +newproject2 @newcontext2 newtag2:newval2")
    
    def test_complete_task_by_index(self) -> None:
        self.todo.complete_task_by_index(0)

        self.assertEqual(self.todo.tasks[0].desc, "task 1")
        self.assertEqual(self.todo.tasks[0].creation_date, "2026-09-17")
        self.assertEqual(self.todo.tasks[0].completion_date, get_current_date())
        self.assertEqual(self.todo.tasks[0].priority, Priority.NONE)
        self.assertEqual(self.todo.tasks[0].projects, ["project1"])
        self.assertEqual(self.todo.tasks[0].contexts, ["context1"])
        self.assertEqual(self.todo.tasks[0].tags, {})
        self.assertEqual(self.todo.tasks[0].get_completed(), True)
        self.assertEqual(str(self.todo.tasks[0]), f"x {get_current_date()} 2026-09-17 task 1 +project1 @context1")
        
    def test_search_by_desc(self) -> None:
        pass
        # self.todo.search_by_desc()

if __name__ == "__main__":
    unittest.main()