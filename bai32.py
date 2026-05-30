import math

class Point:
    def __init__(self, x=0, y=1):
        self.__x = x
        self.__y = y

    def read(self):
        self.__x, self.__y = map(int, input().split())

    def print(self):
        print(f"({self.__x}, {self.__y})", end="")

    def move(self, dx, dy):
        self.__x += dx
        self.__y += dy

    def getX(self):
        return self.__x

    def getY(self):
        return self.__y

    def setXY(self, x, y):
        self.__x = x
        self.__y = y

    def __str__(self):
        return f"({self.__x}, {self.__y})"


class ColorPoint(Point):
    def __init__(self, *args):
        if len(args) == 0:
            super().__init__()
            self.color = "xanh"

        elif len(args) == 3:
            super().__init__(args[0], args[1])
            self.color = args[2]

        elif len(args) == 1:
            cp = args[0]
            super().__init__(cp.getX(), cp.getY())
            self.color = cp.color

    def read(self):
        data = input().split()

        x = int(data[0])
        y = int(data[1])

        self.color = " ".join(data[2:])

        self.setXY(x, y)

    def print(self):
        print(f"({self.getX()}, {self.getY()}): {self.color}")

    def setColor(self, color):
        self.color = color


class ColorPointTest:
    def testCase(self):
        c1 = ColorPoint()
        c1.print()

        c2 = ColorPoint()
        c2.read()
        c2.print()

        c3 = ColorPoint(c2)

        c2.move(5, 5)

        c2.print()
        c3.print()