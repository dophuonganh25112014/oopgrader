import math

class TuLanhTest:
    def testCase(self):

        # đọc dòng 1
        parts1 = input().split('|')
        tu1 = TuLanh(
            parts1[0],
            parts1[1],
            parts1[2],
            parts1[3] == 'True',
            int(parts1[4]),
            int(parts1[5])
        )

        # đọc dòng 2
        parts2 = input().split('|')
        tu2 = TuLanh(
            parts2[0],
            parts2[1],
            parts2[2],
            parts2[3] == 'True',
            int(parts2[4]),
            int(parts2[5])
        )

        SEP = "= = = = = = = ="

        print(SEP)
        tu1.hienThi()

        print(SEP)
        tu2.hienThi()

        print(SEP)