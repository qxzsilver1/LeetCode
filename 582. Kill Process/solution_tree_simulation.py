class Node:
    def __init__(self, val):
        self.val = val
        self.children = []

class Solution:
    def killProcess(self, pid: List[int], ppid: List[int], kill: int) -> List[int]:
        mapping = {}

        for proc_id in pid:
            mapping[proc_id] = Node(proc_id)
        
        for i in range(len(ppid)):
            if ppid[i] > 0:
                mapping[ppid[i]].children.append(mapping[pid[i]])
        
        res = [kill]

        def getChildren(node):
            for child in node.children:
                res.append(child.val)
                getChildren(child)
        
        getChildren(mapping[kill])
        
        return res
