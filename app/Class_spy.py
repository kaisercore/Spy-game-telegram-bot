import random
import config
import app.func_spy as fc
import asyncio

class Game():
    def __init__(self, 
                 id_create : int):
        self.id_create = id_create
        self.list_player = []
        self.mode = 'normal' #false
        self.status_game = 'before_show' #show ,after_show
        self.dict_player = {}
        self.count_spy = 1 
        self.status_count_spy = "normal" #random
        self.current_index = 0
        self.theme = None
        self.secret_word = None
        
    def set_player_list(self, spisok : list):
        self.list_player = spisok
        
    def get_current_mode(self) -> str:
        return self.mode
    
    def set_mode(self, new_mode : str):
        self.mode = new_mode
        
    def new_player(self, player): #бесполезная функция
        if len(self.list_player) < config.MAXSIZE_PLAYER:
            self.list_player.append(player)
            return True
        else:
            return False
        
    def get_max_spy(self) -> int:
        return max(1, (len(self.list_player) + 1) // 3)

    def generate_count_spy(self):
        if getattr(self, 'status_count_spy', 'normal') == 'random':
            self.generate_random_count_spy()
        else:
            self.count_spy = self.get_max_spy()
    
    async def generate_role(self):
        data = await fc.get_word_data()
        self.theme = random.choice(list(data.keys()))
        theme_data = data[self.theme]
        
        self.secret_word = random.choice(theme_data)
        if self.mode == "false":
            spy_word = random.choice(theme_data)
        else:
            spy_word = "Шпион"
        
        players = self.list_player.copy()
        random.shuffle(players)
        num_spy = self.count_spy
        
        spies = players[:num_spy]
        self.dict_player = {}
        for player in players:
            self.dict_player[player] = {}
            if player in spies:
                self.dict_player[player]["word"] = spy_word
                self.dict_player[player]["role"] = "spy"
            else:
                self.dict_player[player]["word"] = self.secret_word
                self.dict_player[player]["role"] = "nospy"
        
        self.current_index = 0
    
    def generate_random_count_spy(self):
        self.count_spy = random.randint(1,len(self.list_player))
        return self.count_spy
    
    def set_status_game(self, status: str):
        self.status_game = str(status)
        
    def set_count_spy(self, num):
        self.count_spy = num
    
    def set_index(self, index:int):
        self.current_index = index
    
        
    