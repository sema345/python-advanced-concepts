
import datetime
class SikiDenetimMeta(type):
    def __new__(cls,classname,bases,attrs):
        saayc=0
        for key,value in attrs.items():
            if callable(value):
                saayc+=1

        if saayc>3:
            raise TypeError("Bu sınıf 3'ten fazla metot içeremez.")  
        


        attrs["olusturulma_tarihi"] = datetime.datetime.now()

        return type.__new__(cls,classname,bases,attrs)
    



class sinif1(metaclass=SikiDenetimMeta):
        def metot1(self):
            pass

        def metot2(self):
            pass

        def metot3(self):
            
            pass

        def metot4(self):
            pass

nesne = sinif1()    
print(nesne.olusturulma_tarihi)