from validate import valid_str

def create_player(name):
    if not valid_str(name):
        print("only valid name")
        return
    return {"name" : name, "cards" : [],"score" : 0}

