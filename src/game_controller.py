from typing import TYPE_CHECKING
from game_model import GameObject

if TYPE_CHECKING:
    from game_view import MainWindow

class GameController:
    def __init__(self):
        self.view = MainWindow()
        self._setSignals()

    def _setSignals(self):
        swapper = self.view.widgetSwapper 
        temp = [swapper.diffView.easyButton, swapper.diffView.mediumButton, swapper.diffView.hardButton, swapper.diffView.nimareButton]

        for btn in temp:
            btn.diff_emitter.connect(lambda arg: self.init_game(arg))

        swapper.inGameView.request_update.connect(self.treat_data)
        swapper.inGameView.game_ended.connect(lambda arg: self.show_results(arg))

    def init_game(self, diff):
        self.game = GameObject(diff)
        self.view.widgetSwapper.inGameView.update_Data(self.game.data_frame.lifes, self.game.data_frame.tries)

    def treat_data(self):
        val = self.view.widgetSwapper.inGameView.getInput()

        self.game_state = self.game.perform_algorithm(val)

        match self.game_state:
            case GameState.GAME_LOST:
                self.game.create_temp_data()

                self.view.widgetSwapper.inGameView.game_ended.emit("l")

            #additonnal during studies: fixed the bug of application that crashes for empty inputs
            case GameState.EMPTY_INPUT:
                self.view.widgetSwapper.inGameView.update_Callback("Please tap a number.")

            case GameState.INVALID_INPUT:
                self.view.widgetSwapper.inGameView.update_Callback("Please tap a number in the specied range.")

            case GameState.INVALID_INT:
                self.view.widgetSwapper.inGameView.update_Callback("Invalid Number. Please try again.")

            case GameState.INVALID_RANGE:
                self.view.widgetSwapper.inGameView.update_Callback("Number out of range. Please try again.")

            case GameState.INVALID_GUESS:
                self.view.widgetSwapper.inGameView.update_Data(self.game.data_frame.lifes, self.game.data_frame.tries)
                self.view.widgetSwapper.inGameView.update_Callback("False ! Try again")

                if self.game.data_frame.formated_input not in self.game.data_frame.inputs:
                    self.game.data_frame.inputs.append(self.game.data_frame.formated_input)
                    self.view.widgetSwapper.inGameView.update_List(self.game.data_frame.formated_input)

                if self.game.data_frame.lifes <= 0:
                    self.game.data_frame.time = self.game.utils.stop_timer()
                    self.game.create_temp_data()
                    self.view.widgetSwapper.inGameView.game_ended.emit("l")

            case GameState.GAME_WON:
                self.game.create_temp_data()

                self.view.widgetSwapper.inGameView.game_ended.emit("w")
                

    def show_results(self, mode: str):
        self.view.widgetSwapper.finalView.setData(self.game.final_data.data_dict["time"], self.game.final_data.data_dict["lifes"], self.game.final_data.data_dict["tries"])

        self.view.widgetSwapper.finalView.setMode(mode)