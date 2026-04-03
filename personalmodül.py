from encodings.punycode import selective_find


class Personal():
    def __init__(self,adi,soyadi,yasi,adresi,cinsiyet,dyeri,maas,favhayvan,favrenk,favsayı):
        self.adi=adi
        self.soyadi=soyadi
        self.yasi=yasi
        self.adresi=adresi
        self.cinsiyet=cinsiyet
        self.dyeri=dyeri
        self.maas=maas
        self.favrenk=favrenk
        self.favsayı = favsayı
        self.__favhayvan= favhayvan

    def hesapla(self):
        self.maas=self.maas*1.2
        print(self.maas)


    def favhayvan(self):
        return self.__favhayvan


    def setfavhayvan(self,yenifavhayvan):
        self.__favhayvan=yenifavhayvan
        return self.__favhayvan

class idareci(Personal):
    def __init__(self,,adi,soyadi,yasi,adresi,cinsiyet,dyeri,maas,favhayvan,favrenk,favsayı, idareci):
        self.unvan=unvan