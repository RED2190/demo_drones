"""
Autopilot - компонент автопилота дрона.

Использует единую шину SystemBus (как и системы).
"""
from typing import Dict, Any, Optional

from shared.base_component import BaseComponent
from shared.topics import ComponentTopics, AutopilotActions
from broker.system_bus import SystemBus


class Autopilot(BaseComponent):
    """
    Компонент автопилота дрона.
    """

    def __init__(
        self,
        component_id: str,
        name: str,
        bus: SystemBus,
    ):
        self.name = name
        self._state = {"altitude": 0}
        super().__init__(
            component_id=component_id,
            component_type="autopilot",
            topic=ComponentTopics.AUTOPILOT,
            bus=bus,
        )
        print(f"Autopilot '{name}' initialized")

    def _register_handlers(self):
        """Регистрация обработчиков для каждого action."""
        self.register_handler(AutopilotActions.BUOY, self._handle_buoy)
        self.register_handler(AutopilotActions.GET_STATE, self._handle_get_state)

    def _handle_buoy(self, message: Dict[str, Any]) -> Dict[str, Any]:
        """
        Обработчик action=buoy.
        Устанавливает высоту 100 метров.
        """
        self._state["altitude"] = 100
        return {"altitude": self._state["altitude"], "from": self.component_id}

    def _handle_get_state(self, message: Dict[str, Any]) -> Dict[str, Any]:
        """
        Обработчик action=get_state.
        Возвращает текущее состояние.
        """
        return {**self._state, "from": self.component_id}
