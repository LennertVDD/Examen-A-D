import Herex_Deel1
import Herex_Deel2
from Voorbeeldexamen.Herex_Deel1 import Player


class PassGraph:
    def __init__(self,players,adj):
        self.players = []
        self.adj = {}

    def add_player(self, player):
        for p in self.players:
            if p.name == player.name:
                return
        self.players.append(player)
        if player.name not in self.adj:
            self.adj[player.name] = []

    def has_player(self, speler):
        if isinstance(speler, Player):
            naam = speler.name
        else:
            naam = speler
        return any(p.name == naam for p in self.players)

    def get_player(self, name):
        for p in self.players:
            if p.name == name:
                return p
        return None

    def add_pass(self, sender, receiver, times=1):
        if times <= 0:
            raise ValueError("times moet groter dan 0 zijn")
        if not self.has_player(sender) or not self.has_player(receiver):
            raise ValueError("Sender en receiver moeten eerst aan de graaf worden toegevoegd")
        lijst = self.adj[sender.name]
        for p in lijst:
            if p.sender == sender and p.receiver == receiver:
                p.nr_of_times += times
                return
        nieuwe_pass = Pass(sender, receiver, times)
        lijst.append(nieuwe_pass)

    def get_pass(self, sender_name, receiver_name):
        # Bestaat deze sender überhaupt in de graaf?
        if sender_name not in self.adj:
            return None
        # Doorloop alle passes die vertrekken van deze sender
        for pas in self.adj[sender_name]:
            if pas.receiver.name == receiver_name:
                return pas
        return None  # niets gevonden

    def neighbors(self, sender_name):
        # Retourneer lege lijst bij onbekende zender
        if sender_name not in self.adj:
            return []

        # Retourneer de lijst van uitgaande passes
        return self.adj[sender_name]




