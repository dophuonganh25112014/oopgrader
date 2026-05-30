import math

class PointTest:
    def testCase(self):

        p1 = Point()
        p1.print()

        p2 = Point()
        p2.read()
        p2.print()

        p2.move(1, 1)
        p2.print()

        print(p2.distance())

    
        