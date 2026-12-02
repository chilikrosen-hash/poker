import random 

SUITS = ["H","S","D","C"]
def create_pocket():
    pocket = []
    for i in range(2,15):
        for s in SUITS:
            pocket.append((i,s))
    return pocket


def shuffling_pocket(pocket):
    for n in range(1000):
        i = random.randint(0,len(pocket)-1)
        j = random.randint(0,len(pocket)-1)
        while i == j:
            j = random.randint(1,len(pocket)-1)
        pocket[i],pocket[j] = pocket[j],pocket[i]

        
def deal_cards(pocket):
    return pocket[:10:2],pocket[1:10:2]

def pick_cards(pocket,num_to_pick):
    new_cards = []
    for i in range(num_to_pick):
        new_cards.append(pocket.pop())
    return new_cards


        