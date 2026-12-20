from copy import deepcopy
from random import randint
from enum import Enum, auto
from PyQt5.QtCore import QElapsedTimer 

class Difficulty:
    difficulty = ""

    attributs = {}

    levels = {
        "easy": {"lifes": 5, "range": [1, 10]},
        "medium": {"lifes": 7, "range": [1, 30]},
        "hard": {"lifes": 10, "range": [1, 100]},
        "nightmare": {"lifes": 15, "range": [1, 1000]},
    }
    
    @classmethod
    def setDifficulty(cls, var: str):
        cls.difficulty = var

        return cls.setAttributs()

    @classmethod
    def getDifficulty(cls):
        return cls.difficulty
    
    @classmethod
    def setAttributs(cls):
        diff = cls.getDifficulty()
        cls.attributs = cls.levels[diff]

    @classmethod
    def getAttributes(cls):
        return deepcopy(cls.attributs)     # Je ne ments pas, c'est Gemini qui m'a apprit cette fonction pour éviter les erreurs de references

    @classmethod
    def reset(cls):
        cls.attributs = {}
        cls.difficulty = ""

class Data:
    def __init__(self):
        super().__init__()
        self.lifes: int
        self.tries: int
        self.range: list
        self.time: int
        self.TARGET: int
        self.input: str
        self.formated_input: int
        self.inputs: list

    def setAttr(self, name, val):
            self.__setattr__(name, val)

    def getAttr(self, attr: str):
        if attr in self.__dict__:
            return self.__dict__[attr]
        
    def reset(self):
        for attr in self.__dict__:
            self.__dict__[attr] = None

class F_Data():
    """ The F_Data class is only used when the game is finished as it stocks data
    and serves as a data center for the save algorithm"""

    def __init__(self, data: Data):
        self.data = data

    def setVartoConst(self):
        LIFES = self.data.lifes
        TRIES = self.data.tries
        RANGE = self.data.range
        TIME  = self.data.time
        
        self.__data = {
            "lifes": LIFES,
            "tries": TRIES,
            "range": RANGE,
            "time": TIME
        }

    @property
    def data_dict(self):
        return self.__data
    
    def reset(self):
        for attr in self.__data:
            self.__data[attr] = None

class Utils:
    def __init__(self, data: Data):
        self.data = data

    def generateRandomNumber(self) -> int:
        return randint(self.data.range[0], self.data.range[-1])

    def setInput(self, value):
        self.data.input = value
    
    def isLifesLeft(self) -> bool:
        if self.data.lifes > 0:
            return True
        else:
            return False

    def isValid(self) -> bool:
        
        if self.data.input.isdigit():
            self.data.formated_input = int(self.data.input)
            return True
        elif self.data.input == "":
            return False
        else: 
            return False

    def isInrange(self) -> bool:  
            if self.data.formated_input >= self.data.range[0] and self.data.formated_input <= self.data.range[1]:
                return True
            else:
                return False
        
    def isCorrect(self) -> bool:
        if self.data.formated_input == self.data.TARGET:
            return True
        else:
            return False

    def generateTimer(self) -> None:
        self.timer = QElapsedTimer()
        self.timer.start()

    def stop_timer(self) -> int:
        return self.timer.elapsed()
        
class GameState(Enum):
    GAME_LOST = auto()
    INVALID_INT = auto()
    INVALID_RANGE = auto()
    INVALID_GUESS = auto()
    GAME_WON = auto()
    EMPTY_INPUT = auto()
    INVALID_INPUT = auto()


class GameObject:
    def __init__(self, diff: str):
        self.init_game(diff)

    def init_game(self, diff):
        """initialyze the game's data structure, difficulty and party attributs"""

        Difficulty.setDifficulty(diff)
        Difficulty.setAttributs()
        
        temp = Difficulty.getAttributes()

        self.data_frame = Data()        
        self.data_frame.setAttr("lifes", temp["lifes"])
        self.data_frame.setAttr("range", temp["range"])
        self.data_frame.setAttr("tries", 0)
        self.data_frame.setAttr("inputs", [])
        
        self.utils = Utils(self.data_frame)
        self.data_frame.setAttr("TARGET", self.utils.generateRandomNumber())
        self.utils.generateTimer()
    
    def perform_algorithm(self, input_val):
        """Define the states of the game"""

        #additionnal during studies LOL:
        if not input_val.strip():
            return GameState.EMPTY_INPUT
        
        if not input_val.isdigit():
            return GameState.INVALID_INPUT

        self.utils.setInput(input_val)

        self.lifes_state = self.utils.isLifesLeft()
        self.valid_state = self.utils.isValid()
        self.range_state = self.utils.isInrange()
        self.guess_state = self.utils.isCorrect()

        if not self.lifes_state:
            self.data_frame.setAttr("time", self.utils.stop_timer())
            return GameState.GAME_LOST
        
        if not self.valid_state:
            return GameState.INVALID_INT
        
        if not self.range_state:
            return GameState.INVALID_RANGE
        else:
            self.update_data()
        
        if not self.guess_state:
            return GameState.INVALID_GUESS
        else:
            self.data_frame.setAttr("time", self.utils.stop_timer())
            return GameState.GAME_WON

    def update_data(self):
        self.data_frame.lifes -= 1
        self.data_frame.tries += 1

    def create_temp_data(self):
        self.final_data = F_Data(self.data_frame)
        self.final_data.setVartoConst()

    def reset_game(self):
        Difficulty.reset()
        self.data_frame.reset()
        self.final_data.reset()