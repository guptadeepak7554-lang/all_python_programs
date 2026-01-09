from abc import ABC, abstractmethod
#abstract class
class shape(ABC):
    @abstractmethod
    def area(self):
        pass
 #concrete classclb
class square(shape):
   def __init__(self, side):
       self. side=side
   def area(self):
       return self.side*self.side
s=square(4)
print("area of square:",s.area())
   



