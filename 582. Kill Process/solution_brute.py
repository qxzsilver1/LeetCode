class Solution:
    def killProcess(self, pid: List[int], ppid: List[int], kill: int) -> List[int]:
        if kill == 0:
            return []
        
        res = [kill]

        for i in range(len(ppid)):
            if ppid[i] == kill:
                res.extend(self.killProcess(pid, ppid, pid[i]))
        
        return res
