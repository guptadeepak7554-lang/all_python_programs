class a:
    def methoda(self):
        print("method of class a")
class b(a):
    def methodb(self):
        print("method of class b")
class c(a):
    def methodc(self):
        print("method of class c") 
class d(b, c):
    def methodd(self):
        print("method of class d")
d = d()
d.methoda()
d.methodb()
d.methodc() 
d.methodd()      