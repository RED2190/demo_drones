"""Тесты для Autopilot."""
import pytest
from unittest.mock import MagicMock

from components.autopilot.src.autopilot import Autopilot


@pytest.fixture
def event_bus():
    """Мок шины событий."""
    return MagicMock()


@pytest.fixture
def component(event_bus):
    """Экземпляр Autopilot с мок-шиной."""
    return Autopilot(
        component_id="test_autopilot",
        name="TestAutopilot",
        bus=event_bus,
    )


def test_subscribe_on_start(component, event_bus):
    """Компонент подписывается на топик при start."""
    component.start()
    event_bus.subscribe.assert_called()


def test_buoy_sets_altitude(component):
    """Команда buoy устанавливает высоту 100 метров."""
    assert component._state["altitude"] == 0

    message = {
        "action": "buoy",
        "sender": "test_client",
        "payload": {},
    }
    result = component._handle_buoy(message)
    assert component._state["altitude"] == 100
    assert result["altitude"] == 100
    assert result["from"] == "test_autopilot"


def test_get_state(component):
    """Get_state возвращает текущее состояние."""
    component._state["altitude"] = 100
    message = {"action": "get_state", "sender": "test_client", "payload": {}}
    result = component._handle_get_state(message)
    assert result["altitude"] == 100
    assert result["from"] == "test_autopilot"


def test_message_routing(component, event_bus):
    """Проверка маршрутизации action через _handle_message."""
    message = {
        "action": "buoy",
        "sender": "test_client",
        "payload": {},
        "reply_to": "replies.test",
        "correlation_id": "abc123",
    }
    component._handle_message(message)
    event_bus.publish.assert_called_once()
