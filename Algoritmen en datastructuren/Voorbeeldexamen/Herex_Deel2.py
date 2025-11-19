from Herex_Deel1 import Player
class Pass:
    def __init__(self, sender, receiver,nr_of_times):
        self.sender = sender
        self.receiver = receiver
        self.nr_of_times = int(nr_of_times)

    def get_weight(self):
        return self.nr_of_times
    def get_start(self):
        return self.sender
    def get_end(self):
        return self.receiver
    def __eq__(self, other):
        if isinstance(other, Pass):
            return self.sender == other.sender and self.receiver == other.receiver
        return False
    def __str__(self):
        return f"Pass from {self.sender} to {self.receiver}"

#testen
p1 = Player("Eden Hazard",10)
p2 = Player("Moussa Dembele", 19)
p3 = Player("Jan Vertonghen", 5)
pa1 = Pass(p1,p2,5)
pa2 = Pass(p2,p3,3)
pa3 = Pass(p3,p1,4)
print(pa1)
print("pa1 == pa2 ?", pa1 == pa2)
print("pa1 == pa3 ?", pa1 == pa3)
print("Weight van pa2:", pa2.get_weight())