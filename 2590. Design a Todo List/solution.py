class TodoList:

    def __init__(self):
        self.tasks = []

    def addTask(self, userId: int, taskDescription: str, dueDate: int, tags: list[str]) -> int:
        self.tasks.append([userId, taskDescription, dueDate, set(tags), False])
        return len(self.tasks)

    def getAllTasks(self, userId: int) -> list[str]:
        return [t[1] for t in sorted(self.tasks, key= lambda t: t[2]) if t[0] == userId and not t[4]]

    def getTasksForTag(self, userId: int, tag: str) -> list[str]:
        return [t[1] for t in sorted(self.tasks, key= lambda t: t[2]) if t[0] == userId and not t[4] and tag in t[3]]

    def completeTask(self, userId: int, taskId: int) -> None:
        if 1 <= taskId <= len(self.tasks) and self.tasks[taskId - 1][0] == userId:
            self.tasks[taskId - 1][4] = True


# Your TodoList object will be instantiated and called as such:
# obj = TodoList()
# param_1 = obj.addTask(userId,taskDescription,dueDate,tags)
# param_2 = obj.getAllTasks(userId)
# param_3 = obj.getTasksForTag(userId,tag)
# obj.completeTask(userId,taskId)
