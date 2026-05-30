class LineSegmentTest:

    def testCase(self):
        x1, y1, x2, y2 = map(int, input().split())

        S1 = LineSegment(x1, y1, x2, y2)

        S1.print()

        print(S1.length())

        print(S1.angle())

        S2 = LineSegment(S1)

        S2.move(1, 1)

        S2.print()

        S1.print() 