from ubus import hostapd_status


def test_the_status_text_carries_the_count_beside_its_interface():
    status = hostapd_status("wlan0", 12)

    lines = status["stdout"].splitlines()
    assert status["code"] == 0
    assert "bss[0]=wlan0" in lines
    assert "num_sta[0]=12" in lines
