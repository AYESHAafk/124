class person():
    def __init__(self,job,perfect):
        self.job=job
        self.perfect=perfect
    def display(self):
        print("his job is ",self.job)
        print("is he perfect?",self.perfect)

class emp(person):
    def __init__(self,job,perfect,name,age):
        self.name="bob"
        self.age=36
        person.__init__(self,job,perfect)

object=emp("teacher",True,"bob",36)
object.display()


    


