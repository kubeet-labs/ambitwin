from itertools import count

from app.tokens import Sighting, Tokens

PHONE = "aa:bb:cc:00:00:01"


def _numbered() -> Tokens:
    numbers = count(1)
    return Tokens(forget_after_ticks=3, mint=lambda: f"t{next(numbers)}")


def test_a_connected_phone_keeps_one_token_while_it_stays():
    tokens = _numbered()

    first = tokens.observe([("ap-a", PHONE, -60)])
    second = tokens.observe([("ap-b", PHONE, -66)])

    assert first == [Sighting("t1", "ap-a", -60)]
    assert second == [Sighting("t1", "ap-b", -66)]


def test_every_row_of_one_phone_carries_its_one_token():
    tokens = _numbered()

    sightings = tokens.observe([("ap-a", PHONE, -60), ("ap-b", PHONE, -71)])

    assert {sighting.token for sighting in sightings} == {"t1"}


def test_a_phone_missing_for_fewer_ticks_than_the_limit_keeps_its_token():
    tokens = _numbered()
    tokens.observe([("ap-a", PHONE, -60)])
    tokens.observe([])
    tokens.observe([])

    sightings = tokens.observe([("ap-a", PHONE, -60)])

    assert sightings == [Sighting("t1", "ap-a", -60)]


def test_a_phone_gone_for_the_limit_comes_back_as_a_stranger():
    tokens = _numbered()
    tokens.observe([("ap-a", PHONE, -60)])
    for _ in range(3):
        tokens.observe([])

    sightings = tokens.observe([("ap-a", PHONE, -60)])

    assert sightings == [Sighting("t2", "ap-a", -60)]


def test_a_token_is_random_not_derived_from_the_address():
    one, other = Tokens(), Tokens()

    (mine,) = one.observe([("ap-a", PHONE, -60)])
    (theirs,) = other.observe([("ap-a", PHONE, -60)])

    assert mine.token != theirs.token
    assert PHONE.replace(":", "") not in mine.token


def test_nothing_observed_carries_an_address():
    assert PHONE not in repr(Tokens().observe([("ap-a", PHONE, -60)]))
