class dads():
    def __init__(self,eye,aggressive):
        self.eye="blue"
        self.aggressive=True
    def display(self):
        print("the eye color is ",self.eye)
        print("he is aggressive")

class son(dads):
    def __init__(self, eye, aggressive,name):
        self.name="ava"
        dads.__init__(self,eye,aggressive)

ob=son("blue",True,"ava")
ob.display()


