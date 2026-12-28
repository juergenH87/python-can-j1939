from unittest.mock import Mock

from j1939 import ElectronicControlUnit


def test_remove_adjacent_registrations():
    ecu = Mock()
    first, second = object(), object()
    ecu._timer_events = [{'callback': cb} for cb in (first, second, second, first)]
    ElectronicControlUnit.remove_timer(ecu, second)
    assert [event['callback'] for event in ecu._timer_events] == [first, first]
    ecu._job_thread_wakeup.assert_called_once_with()
