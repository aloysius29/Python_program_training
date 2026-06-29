class Visacard:
    def __init__(self,holder_name,card_number):
        self.holder_name=holder_name
        self.card_number=card_number
    def display_details(self):
        print(self.holder_name)
        print(self.card_number)
    def compute_rewards(self,purchase_type,amount):
        reward=amount*0.01
        print("the reward",reward)
class hpvisacard(Visacard):
    def compute_rewards(self,purchase_type,amount):
        reward=amount*0.01
        if purchase_type=="fuel":
            reward+=10
        print("reawrd",reward)
#input
card_type=input("enetr").strip()
if card_type not in ["visa","hpvisa"]:    
    print("invaliid")
else:
    holder_name=input("enetr name")
    card_number=input("enetr card number").strip()
    amount=float(input("enetr amount"))
    purchase_type=input("enetr typr").strip()
if card_type=="visa":
    card=Visacard(holder_name,card_number)
else:
    card=hpvisacard(holder_name,card_number)
card.display_details()
card.compute_rewards(purchase_type,amount)