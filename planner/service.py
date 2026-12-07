from . import model, storage
class Planner:
    def __init__(self,path): self.path=path
    def tasks(self): return sorted(storage.load(self.path)["tasks"],key=lambda t:(t["due"],t["id"]))
    def add(self,title,due):
        title=model.title(title); due=model.due(due); data=storage.load(self.path)
        task={"id":data["next_id"],"title":title,"due":due,"completed":False}
        data["next_id"]+=1; data["tasks"].append(task); storage.save(self.path,data); return task
    def complete(self,identifier):
        data=storage.load(self.path)
        for task in data["tasks"]:
            if task["id"]==identifier:
                task["completed"]=True; storage.save(self.path,data); return task
        raise ValueError("Task ID was not found.")
    def delete(self,identifier):
        data=storage.load(self.path); kept=[t for t in data["tasks"] if t["id"]!=identifier]
        if len(kept)==len(data["tasks"]): raise ValueError("Task ID was not found.")
        data["tasks"]=kept; storage.save(self.path,data)
