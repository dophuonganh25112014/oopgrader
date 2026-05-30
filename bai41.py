class TuLanh:
    def __init__(self, nhanhieu="Elextrolux", maso="UNKNOWN",
                 nuocsx="Việt Nam", tkdien=True,
                 dungtich=256, gia=7000000):

        if isinstance(nhanhieu, TuLanh):
            tl = nhanhieu
            self.__nhanhieu = tl.__nhanhieu
            self.__maso = tl.__maso
            self.__nuocsx = tl.__nuocsx
            self.__tkdien = tl.__tkdien
            self.__dungtich = tl.__dungtich
            self.__gia = tl.__gia
        else:
            self.__nhanhieu = nhanhieu
            self.__maso = maso
            self.__nuocsx = nuocsx
            self.__tkdien = tkdien
            self.__dungtich = dungtich
            self.__gia = gia

    def makeCopy(self, tl):
        self.__nhanhieu = tl.__nhanhieu
        self.__maso = tl.__maso
        self.__nuocsx = tl.__nuocsx
        self.__tkdien = tl.__tkdien
        self.__dungtich = tl.__dungtich
        self.__gia = tl.__gia

    def nhapThongTin(self):
        self.__nhanhieu = input()
        self.__maso = input()
        self.__nuocsx = input()
        self.__tkdien = (input() == "True")
        self.__dungtich = int(input())
        self.__gia = int(input())

    def hienThi(self):
        print(self)

    def layNhanHieu(self):
        return self.__nhanhieu

    def layGia(self):
        return self.__gia

    
    def soNguoiSD(self):
        return self.__dungtich // 100


    def cungNhanHieu(self, tl):
        return self.__nhanhieu == tl.__nhanhieu

    
    def nhHon(self, tl):
        return self.__dungtich < tl.__dungtich

    
    def __str__(self):
        tk = "Có" if self.__tkdien else "Không"

        return (
            f"Nhãn hiệu: {self.__nhanhieu}\n"
            f"Mã số: {self.__maso}\n"
            f"Nước SX: {self.__nuocsx}\n"
            f"T/K điện: {tk}\n"
            f"Dung tích: {self.__dungtich}L\n"
            f"Giá: {self.__gia}VNĐ"
        )