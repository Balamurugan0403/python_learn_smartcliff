class TeamMember:
    def __init__(self,name,uid):
        self.name=name
        self.uid=uid
    def display(self):
        print(f"Team Member:{self.name},UID:{self.uid}")
class Worker:
    def __init__(self,pay,jobtitle):
        self.pay=pay
        self.jobtitle=jobtitle
    def display(self):
        print(f"Worker:{self.jobtitle},Pay:{self.pay}")
class TeamLeader(TeamMember,Worker):
     def __init__(self,name,uid,pay,jobtitle,exp):
        self.exp=exp
        super().__init__(name,uid)
        Worker.__init__(self,pay,jobtitle)
     def display(self):
        super().display()
        print(f"Experience:{self.exp}")
obj = TeamLeader("Bala", 101, 50000, "Software Engineer", 5)
obj.display()  #super uses the order of inheritance of parent class inorder the mro changes
