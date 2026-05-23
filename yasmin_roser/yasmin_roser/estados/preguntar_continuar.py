from yasmin import State
from yasmin.blackboard import Blackboard
from yasmin_roser.utils.voz import preguntar_continuar 

class Preguntar(State):
    def __init__(self) -> None:
        super().__init__(outcomes=["succeeded", "aborted", "canceled"])

    def execute(self, blackboard: Blackboard) -> str:
        respuesta = preguntar_continuar()
        if respuesta is None:
            return "aborted"
        elif respuesta is False:
            return "canceled"
        elif respuesta is True:
            return "succeeded"

        else:
            return "aborted"