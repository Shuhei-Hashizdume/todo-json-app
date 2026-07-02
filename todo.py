class Todo:
    def __init__(self,name):
        self.name = name
        self.is_completed = False

    def complete(self):
        self.is_completed = True

          