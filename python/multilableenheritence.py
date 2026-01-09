class grandparent:
    def house(self):
        print("grandparent's house")
class parent(grandparent):
    def car(self):
        print("parent's car")
class child(parent):
    def bike(self):
        print("child's bike")
child=child()
child.house()
child.car()
child.bike()
        
                        