class llms:
    
    token_size = 100
    
    def __init__(self, query):
        self.query = query
    
    def openai(self):
        print(f"Hi i am openai, {self.query} .")
    
    def claudeai(self):
        print("Hi i am claudeai")
    
    def llama(self):
        print("Hi i am llama")
        
if __name__ == "__main__":
    obj = llms("This is from parent")
    obj.openai()