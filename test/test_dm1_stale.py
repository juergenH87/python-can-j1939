from unittest.mock import Mock

from j1939 import Dm1, ParameterGroupNumber


def test_bad_length_does_not_repeat_faults():
    dm = Dm1(Mock())
    callback = Mock()
    dm.subscribe(callback)
    pgn = ParameterGroupNumber.PGN.DM01
    dm._receive(6, pgn, 1, 1, [0, 0, 1, 0, 0, 0])
    dm._receive(6, pgn, 1, 2, [0])
    dm._receive(6, pgn, 1, 3, [0] * 7)
    dm._receive(6, pgn, 1, 4, [0] * 8)
    assert [call.args[-1] for call in callback.call_args_list] == [1, 4]
    assert callback.call_args_list[0].args[2][0]['spn'] == 1
    assert callback.call_args_list[1].args[2] == []
