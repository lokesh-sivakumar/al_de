from firstclass import llms

class model(llms):
    
    def __init__(self, model, query):
        self.model = model
        llms.__init__(self,query)
        
    def showme(self):
        print(f"Hi i am from {self.model}")
        llms.openai(self)
        
obj = model("openai", "by lokesh a data engineer")
obj.showme()