import re
from datetime import date, datetime
from typing import override

from tallies.filters import *
from tallies.priority import *

class Todo:
    """A class representing a single todo.txt file's todo items."""


    def __init__(self, file: str) -> None:
        """
        Initialize a Todo object from a file. Will not create file if it does not exist.

        :param file: Relative path to the todo.txt formatted file
        :type file: str
        """
        self.file: str = file
        self.tasks: list[Task] = []

        with open(file, "r") as f:
            for line in f.readlines():
                parse: Task | None = self.__parse_line(line)
                if parse:
                    self.add_task(parse)

    def __save(self) -> None:
        """
        Save the file.
        """
        with open(self.file, "w") as f:
            for task in self.tasks:
                _ = f.write(str(task) + "\n")

    def __parse_line(self, line: str) -> Task | None:
        """
        Parse a single line of todo.txt formatted string into a Task object.

        :param line: todo.txt formatted string
        :type line: str
        :return: Task created, if parsing is successful
        :rtype: Task | None
        """
        task: Task = Task("")

        parts: list[str] = line.split()

        # Is the task completed
        if parts[0] == "x":
            task.complete_task()
            _ = parts.pop(0)

        # Is the task prioritized
        if "(" in parts[0]:
            if parts[0][1].isupper() and parts[0][1].isalpha():
                task.priority = Priority[parts[0][1]]
            _ = parts.pop(0)
        else:
            task.priority = Priority.NONE

        # If it has 1 date, assume creation date, if it has 2 dates, it is both
        date1_match: re.Match[str] | None = re.match(r"\d{4}-\d{2}-\d{2}", parts[0])
        date2_match: re.Match[str] | None = re.match(r"\d{4}-\d{2}-\d{2}", parts[1])

        # If two dates
        if date1_match and date2_match:
            task.completion_date = parts[0]
            task.creation_date = parts[1]
            _ = parts.pop(0)
            _ = parts.pop(0)

        # If one date
        elif date1_match and date2_match is None:
            task.creation_date = parts[0]
            _ = parts.pop(0)

        # What projects are specified
        projects: list[str] = re.findall(r"\+(\S+)", line)
        if projects:
            for proj in projects:
                task.projects.append(proj)
                _ = parts.remove("+" + proj)

        # What contexts are specified
        contexts: list[str] = re.findall(r"@(\S+)", line)
        if contexts:
            for ctx in contexts:
                task.contexts.append(ctx)
                _ = parts.remove("@" + ctx)

        # What special tags are specified
        tags: dict[str, str] = {}
        tags_list: list[str] = re.findall(r"(\S+):(\S+)", line)
        for tag in tags_list:
            tags[tag[0]] = tag[1]
            _ = parts.remove(tag[0] + ":" + tag[1])
        task.tags = tags

        # Description
        task.desc = " ".join(parts)

        return task

    def add_task(self, task: Task) -> None:
        """
        Adds a task from a predefined Task object. To create a task and add it simultaneously, use create_task.

        :param task: Task to add.
        """
        self.tasks.append(task)
        self.__save()

    def create_task(
        self,
        desc: str = "Task",
        creation_date: str | None = None,
        completion_date: str | None = None,
        priority: Priority | None = None,
        projects: list[str] | None = None,
        contexts: list[str] | None = None,
        tags: dict[str, str] | None = None,
        completed: bool = False,
    ) -> Task:
        """
        Create a new task without a predefined task object and return it. For adding a predefined Task object, use add_task.

        :param desc: Description of the task
        :type desc: str
        :param creation_date: Date of creation in format YYYY-MM-DD, defaults to current system day
        :type creation_date: str | None, optional
        :param completion_date: Date of task completion, defaults to None. A provided value implicates completed true
        :type completion_date: str | None, optional
        :param priority: Priority of task, defaults to None
        :type priority: Priority | None, optional
        :param projects: Projects the task is a subtask of, defaults to None
        :type projects: list[str] | None, optional
        :param contexts: Contexts the task exists in, defaults to None
        :type contexts: list[str] | None, optional
        :param tags: Custom data tags for the task, defaults to None
        :type tags: dict[str, str] | None, optional
        :param completed: Whether or not the task is completed, defaults to False
        :type completed: bool, optional
        :return: The created Task object
        :rtype: Task
        """
        task = Task(
            desc,
            creation_date,
            completion_date,
            priority,
            projects,
            contexts,
            tags,
            completed,
        )
        self.add_task(task)
        return task

    def complete_task_by_index(self, index: int) -> None:
        """
        Set the completion status of a

        :param index: _description_
        :type index: int
        """
        self.tasks[index].complete_task()
        self.__save()

    def complete_task(self, task: Task) -> None:
        """
        Complete a task by passing in a Task object.

        :param task: The task to complete.
        :type task: Task
        """
        task.complete_task()
        self.__save()

    def search_by_desc(
        self, query: str, case_sensitive: bool = False
    ) -> list[Task] | None:
        """
        Search for a task by description.

        :param query: The description to search for.
        :type query: str
        :param case_sensitive: Whether or not the query should be case-sensitive, defaults to False
        :type case_sensitive: bool, optional
        :return: A list of matching tasks, if any.
        :rtype: list[Task] | None
        """
        result: list[Task] = (
            [task for task in self.tasks if query in task.desc]
            if case_sensitive
            else [task for task in self.tasks if query.upper() in task.desc.upper()]
        )
        return sorted(result, key=lambda t: t.desc)
    
    @staticmethod
    def filter_tasks(tasks: list[Task], *args: Filter) -> list[Task]:
        """
        Filter a list of tasks using filters in sequence.

        :param tasks: The list of tasks to filter.
        :type tasks: list[Task]
        :param *args: Any Filters.
        :type *args: Filter
        :return: A list of matching tasks.
        :rtype: list[Task]
        """
        out: list[Task] = tasks
        for filter in args:
            if isinstance(filter, FilterPriority):
                out = out
                # return [task for task in out if task.priority]
            elif isinstance(filter, FilterProjects):
                out = [task for task in out if filter.value in task.projects]
            elif isinstance(filter, FilterContexts):
                out = [task for task in out if filter.value in task.contexts]
        return out
    
    def filter(self, *args: Filter) -> list[Task]:
        """
        Filter the tasks loaded in the current instance using filters in sequence.
        
        :param *args: Any Filters.
        :type *args: Filter
        :return: A list of matching tasks.
        :rtype: list[Task]
        """
        return self.filter_tasks(self.tasks, *args)
    
    @staticmethod
    def convert_date_str_to_date(date_str: str) -> date:
        """
        Convert date strings into datetime.date objects.

        :param date_str: The date string.
        :type date_str: str
        :return: A datetime.date object.
        :rtype: date
        """
        year, month, day = list(map(int, date_str.split("-")))
        return date(year, month, day)

class Task:
    """A class representing a single task."""

    def __init__(
        self,
        desc: str,
        creation_date: str | None = None,
        completion_date: str | None = None,
        priority: Priority = Priority.NONE,
        projects: list[str] | None = None,
        contexts: list[str] | None = None,
        tags: dict[str, str] | None = None,
        completed: bool = False,
    ) -> None:
        """
        Initialize a Task object.

        :param desc: Description of the task
        :type desc: str
        :param creation_date: Date of creation in format YYYY-MM-DD, defaults to current system day
        :type creation_date: str | None, optional
        :param completion_date: Date of task completion, defaults to None. A provided value implicates completed true
        :type completion_date: str | None, optional
        :param priority: Priority of task, defaults to None
        :type priority: Priority | None, optional
        :param projects: Projects the task is a subtask of, defaults to None
        :type projects: list[str] | None, optional
        :param contexts: Contexts the task exists in, defaults to None
        :type contexts: list[str] | None, optional
        :param tags: Custom data tags for the task, defaults to None
        :type tags: dict[str, str] | None, optional
        :param completed: Whether or not the task is completed, defaults to False
        :type completed: bool, optional
        """
        self.desc: str = desc
        self.creation_date: str | None = creation_date
        self.completion_date: str | None = completion_date
        self.priority: Priority = priority
        self.projects: list[str] = projects if projects is not None else []
        self.contexts: list[str] = contexts if contexts is not None else []
        self.tags: dict[str, str] = tags if tags is not None else {}
        self.__completed: bool = completed

        if not creation_date:
            self.creation_date = get_current_date()

    def complete_task(self) -> None:
        """
        Set the task's completion status to true. Completion date will not be updated if called when the task is already complete.
        """

        if not self.__completed:
            self.__completed = True
            self.completion_date = get_current_date()

    def uncomplete_task(self) -> None:
        """
        Set the task's completion status to false.
        """
        self.__completed = False
        self.completion_date = None

    def set_completed(self, status: bool) -> None:
        """
        Set the completion status of the task. Completion date will not be updated if set to True when the task is already complete.

        :param status: Completion status to set the task to
        :type status: bool
        """
        if status:
            self.complete_task()
        else:
            self.uncomplete_task()

    def get_completed(self) -> bool:
        """
        Returns the completion status of the task.

        :return: Completion status of the task
        :rtype: bool
        """
        return self.__completed

    @override
    def __str__(self) -> str:
        """
        Returns a properly-formatted todo.txt string.

        :return: todo.txt string
        :rtype: str
        """
        out: str = ""

        out += "x " if self.__completed else ""

        out += f"({self.priority.name}) " if self.priority != Priority.NONE else ""

        out += self.completion_date + " " if self.__completed and self.completion_date != None else ""

        out += self.creation_date + " " if self.creation_date else ""

        out += self.desc.strip() + " "

        out += (
            " ".join(["+" + proj for proj in self.projects]) + " "
            if len(self.projects) > 0
            else ""
        )

        out += (
            " ".join(["@" + ctx for ctx in self.contexts]) + " "
            if len(self.contexts) > 0
            else ""
        )

        for key, value in self.tags.items():
            out += f"{key}:{value} "

        return out.strip()


def get_current_date() -> str:
    """
    Returns the current date in todo.txt format (YYYY-MM-DD).

    :return: Formatted current date
    :rtype: str
    """
    return datetime.today().strftime("%Y-%m-%d")


if __name__ == "__main__":
    todo: Todo = Todo("todo.txt")

    t = todo.create_task("new task")
    todo.complete_task(t)

    # todo.create_task("Do something cool", projects=["project"], contexts=["context"])
    # todo.create_task("Do something cool but i did it", priority=Priority.A, completed=False, projects=["project"], contexts=["context"])
    # todo.create_task("Special args task", completed=False, tags={"due": "2026-09-17", "awesome": "yes"})

    # s: list[Task] | None = todo.search_by_desc("cool")
    # if s:
    #     for t in s:
    #         # print(t)
    #         print()

    # s2 = todo.search_by_desc("did it")
    # if s2 and len(s2) > 0:
    #     todo.complete_task(s2[0])

    # todo.complete_task_by_index(2)

    # for task in todo.tasks:
    #     print(str(task))
