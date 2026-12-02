from players import create_player
from cards import pick_cards,create_pocket,shuffling_pocket,deal_cards
from validate import check_if_change,check_win,check_p_hand


def start_game():
    p = create_player("Player")
    pc = create_player("Computer")
    for i in range(10):
        cards = create_pocket()
        shuffling_pocket(cards)
        p["cards"],pc["cards"] = deal_cards(cards)
        score,dict_score = turn_round([p],pc,cards)
        if score > 5:
            for k,v in dict_score.items():
                if v == score:
                    print(f"{k} win the game!")
            return
    print("Draw! no one win the game.")
def turn_round(players,pc,shuffle_cards):
    has_been_change = {}
    for p in players:
        actual_card = []
        for i,val in enumerate(p["cards"],0):
            actual_card.append(f'[{i+1}] {str(val[0])+val[1]}')
        show_player_card(actual_card)
        indexes = check_if_change()
        if len(indexes)>0:
            change_cards(p,indexes,shuffle_cards)
            has_been_change[p["name"]] = len(indexes)
    print(f"""
Your final hand: {p["cards"]}
        """)
    pc['card'],num_of_change = change_pc_cards(pc["cards"],shuffle_cards)
    has_been_change["Computer"] = num_of_change
    print(f"Computer hand: {pc['cards']}")
    print(f"Cards replaced: {has_been_change}")

    new_list = players.copy()
    new_list.append(pc)
    winner = check_win(new_list)
    print(f"{winner} win the hand ")
    scores = {}
    for p in new_list:
        if p["name"] == winner: 
            p["score"] +=1
    for p in new_list:
        if not p["name"] in scores:
            scores[p["name"]] = p["score"]
    print(f"Scores: {scores}")
    return max(scores.values()),scores
        
def change_pc_cards(cards,shuffle_cards):
    dic = {}
    to_keep = []
    flag,res = check_p_hand(cards)       
    if flag in ["four","full_house","flush"]:
        return cards,0
    elif flag == "single":
        cards = sorted(cards,key=lambda x : x[0])
        new_cards = cards[:2]
        new_cards.extend([shuffle_cards.pop(),shuffle_cards.pop(),shuffle_cards.pop()])
        return new_cards,3
    elif flag == "double": 
        for c in cards:
            if str(c[0]) not in dic:
                dic[str(c[0])] = 1    
            else:
                dic[str(c[0])] += 1
        to_keep_int = 0
        for k,v in dic.items():
            if v == 2:
                to_keep_int = int(k)
                break
        for c in cards:
            if c[0] == to_keep_int:
                to_keep.append(c)
        to_keep.extend([shuffle_cards.pop(),shuffle_cards.pop(),shuffle_cards.pop()])
        return to_keep,3
    elif flag == "2double":
        to_keep_int = []
        for c in cards:
            if not str(c[0]) in dic:
                dic[(c[0])] = 1
            else: 
                dic[(c[0])] += 1
        for k,v in dic.items():
            if v == 2:
                to_keep_int.append(int(k)) 
        
        for c in cards:
            if c[0] in to_keep_int:
                to_keep.append(c)
        to_keep.append(shuffle_cards.pop())
        return to_keep,1
    
    elif flag == "three":
        for c in cards:
            if str(c[0]) not in dic:
                dic[str(c[0])] = 1   
            else:
                dic[str(c[0])] += 1
        to_keep_int = 0
        for k,v in dic.items():
            if v == 3:
                to_keep_int = int(k)
                break
        for c in cards:
            if c[0] == to_keep_int:
                to_keep.append(c)
        to_keep.extend([shuffle_cards.pop(),shuffle_cards.pop()])       
        return to_keep,2
    
        
                
                 
        
 
def change_cards(player,indexes,shuffle_cards):
     for c in range(len(player["cards"])):
        
        if c+1 in indexes:    
            player["cards"][c] = shuffle_cards.pop()
         
 
        
def show_player_card(card):
    print(f"your hand: {' '.join(card)}")
    
    
if __name__ == "__main__":
    start_game()

    
    
        
        
        

    
    
    