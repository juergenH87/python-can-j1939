from unittest.mock import Mock

import j1939


def test_dm22_request_encodes_all_spn_bits():
    ca = Mock()
    spn = 0x7ABCD  # uses the 3 most significant of the 19 bits
    j1939.Dm22(ca).request_clear_act_dtc(0x10, spn=spn, fmi=0x1F)

    data = ca.send_pgn.call_args[0][4]
    dtc = j1939.DTC(dtc=data[5] | (data[6] << 8) | (data[7] << 16))
    assert dtc.spn == spn
    assert dtc.fmi == 0x1F
