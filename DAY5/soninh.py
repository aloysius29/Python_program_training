class gfather:
    def skill(self):
        print("eating")
class father(gfather):
    def fskill(self):
        print("money")
class son(father):
    def sskill(self):
        print("1.unemploy \n2.eat")
son=son()
son.sskill()
son.fskill()
father=father()
father.fskill()