from yasmin import State
from yasmin.blackboard import Blackboard
from yasmin_roser.utils.voz import hablar  

class HablarTexto(State):
    def __init__(self, texto: str) -> None:
        super().__init__(outcomes=["succeeded", "canceled"])
        self.texto = texto

    def execute(self, blackboard: Blackboard) -> str:
        hablar(self.texto) 
        
        return "succeeded"
