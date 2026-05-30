import math 
class Point:
    def __init__(self, x=0 , y=1):
        self.__x = x
        self.__y = y 
        
    def read(self):
        x,y = map(int , input().split())
        self.__x = x
        self.__y = y
        
    def print(self):
        print (f"({self.__x}, {self.__y})") 
    
    def move( self , dx ,dy):
        self.__x += dx
        self.__y += dy
        
    def getX(self):
        return self.__x 
    
    def getY(self):
        return self.__y
            
    def distance(self):
        return math.sqrt ( self.__x**2 + self.__y**2)
    def distanceTo(self , P):
        return math.sqrt((P.__x - self.__x)**2 + (P.__y - self.__y)**2)

class LineSegment:

    def __init__(self, *args):
        if len(args) == 0:
            self.__d1 = Point(8, 5)
            self.__d2 = Point(1, 0)
        elif len(args) == 2:
            self.__d1 = args[0]
            self.__d2 = args[1]
        elif len(args) == 4:
            self.__d1 = Point(args[0], args[1])
            self.__d2 = Point(args[2], args[3])
        elif len(args) == 1:
            S = args[0]
            self.__d1 = Point(S.__d1.getX(), S.__d1.getY())
            self.__d2 = Point(S.__d2.getX(), S.__d2.getY())

    def read(self):
        x1, y1, x2, y2 = map(int, input().split())
        self.__d1 = Point(x1, y1)
        self.__d2 = Point(x2, y2)

    def print(self):
        print(f"[({self.__d1.getX()}, {self.__d1.getY()}); ({self.__d2.getX()}, {self.__d2.getY()})]")

    def move(self, dx, dy):
        self.__d1.move(dx, dy)
        self.__d2.move(dx, dy)

    def length(self):
        return self.__d1.distanceTo(self.__d2)

    def angle(self):
        dx = self.__d2.getX() - self.__d1.getX()
        dy = self.__d2.getY() - self.__d1.getY()

        goc = math.degrees(math.atan2(dy, dx))
        if goc < 0:
            goc += 360

        return round(goc)