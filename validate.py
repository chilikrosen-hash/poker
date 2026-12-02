

def valid_str(str1):
    return str1.strip()

def check_if_change():
    user_input = False
    while not user_input:
        user_choice = input("Replace up to 3 cards (Enter to keep all) ")
        if user_choice.replace(" ","").isdigit():
            indexes = user_choice.split()
            if 0 < len(indexes) <= 3:
                if len(set(indexes)) == len(indexes):
                    flag = True
                    for i in indexes:
                        if int(i) not in(1,2,3,4,5):
                            flag = False
                    if flag:
                        return [int(i) for i in indexes]
                    
        elif not valid_str(user_choice):
            return [] 
        
def check_win(players):
    data_win = [] 
    for player in players:
        flag,val = check_p_hand(player["cards"])
        data_win.append((player["name"],flag,val))
    
    for option in ["four","full_house","flush","three","2double","double","single"]:
        data = filter_wins_option(data_win,option)
        if len(data) ==1 :
            return data[0][0]
        elif len(data)>1:
            if option != "2double":
                best_val = 0
                best_win = ""
                for res in data:
                    if res[2] > best_val:
                        best_val = res[2]
                        best_win = res[0]
                return best_win
            elif option == "2double":
                res = compare_double(data)
                if res == "Taco":
                    return "Taco"
                else:
                    for i in range(len(data)):
                        for c in data[i][2]:
                            if c == res:
                                return data[i][0]
                            
                
def compare_double(data):
        best_first_d = []
        winner_n = 0
        for res in data:
            actual_best_d = max(res[2][1],res[2][3])
            if  len(best_first_d) == 0:
                best_first_d.append(actual_best_d)
            elif len(best_first_d)>0:
                if best_first_d[-1][0] == actual_best_d[0]:
                    best_second_d = []
                    for res in data:
                        actual_best_d = min(res[2][1],res[2][3])
                        if len(best_second_d) == 0:
                            best_second_d.append(actual_best_d)
                        elif len(best_second_d)>0:
                            if best_second_d[-1][0] == actual_best_d[0]:
                                best_third_d = ()
                                for res in data:
                                    actual_l = [res[2][1][0],res[2][3][0]]
                                    actual_best_n = [n for n in res[2] if not n[0] in actual_l]
                                    actual_best_n = actual_best_n[0]
                                    if best_third_d == ():
                                        best_third_d = actual_best_n
                                    elif best_third_d[0] >0:
                                        if best_third_d[0] == actual_best_n[0]:
                                            return "Taco"    
                                    winner_n = max(best_third_d,actual_best_n,key= lambda X:X[0])         
                            elif best_second_d[-1] < actual_best_d:
                                winner_n = actual_best_d        
                            elif best_second_d[-1] > actual_best_d:
                                winner_n = best_second_d[-1]   
                                 
                elif best_first_d[-1] < actual_best_d:
                    winner_n = actual_best_d
                elif best_first_d[-1] > actual_best_d:
                    winner_n = best_first_d[-1]
        return winner_n
                
                                         

def filter_wins_option(data_win,key):
    return [d for d in data_win if d[1] == key]
        
        

def full_house(cards):
    val = [c[0] for c in cards]
    if len(set(val)) == 2:
        return check_multi(cards,3)
    
def flush(cards):
    typ = [c[1] for c in cards]
    if len(set(typ)) == 1:
        return sum([c[0] for c in cards])
    return False

def check_multi(cards,multi):
    dic = {}
    for n,s in cards:
        if not str(n) in dic:
            dic[str(n)] = 1
        else:
            dic[str(n)]+=1
    for k,v in dic.items():
        if v == multi:
            return int(k)
    return False

def tow_double(cards):
    dic = {}
    counter = 0
    for n,s in cards:
        if  not str(n) in dic:
            dic[str(n)] = 1
        else:
            dic[str(n)]+=1
    for k,v in dic.items():
        if v == 2:
           counter+=1
    if counter == 2:
        return sorted(cards,key=lambda x : x[0])
        
    return False
    
    
            
    
    
        
def check_p_hand(cards):
    if not check_multi(cards,4):
        if not full_house(cards):
            if not flush(cards):
                if not check_multi(cards,3):
                    if not tow_double(cards):
                        if not check_multi(cards,2):
                            return "single",max(cards,key=lambda x :x[0])[0]
                        else:
                            return "double",check_multi(cards,2)
                    else:
                        return "2double",tow_double(cards)
                else:
                    return "three",check_multi(cards,3)
            else:
                return "flush",flush(cards)
        else:
            return "full_house",full_house(cards)
    else:
        return "four",check_multi(cards,4)
        
        

