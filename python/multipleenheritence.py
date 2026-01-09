class father:
    def skill(self):
        print("gardening programming")
class mother:
    def talent(self):
        print("painting singing")
class child(father,mother):
    def hobbies(self):
        print("reading") 
child=child()
child.skill()
child.talent()
child.hobbies()

                      