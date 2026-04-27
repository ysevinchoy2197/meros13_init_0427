#13-misol
class Bino:
    def __init__(self, manzil):
        self.manzil = manzil

    def info(self):
        print("Bino mavjud")

class Maktab(Bino):


    def info(self):
        print("Bu maktab")

b1 = Bino("vzf")
m1 = Maktab("12")

b1.info()
m1.info()
