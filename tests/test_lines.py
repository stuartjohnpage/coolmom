"""Every line must survive .format() — a stray brace in a new line would
otherwise only blow up in production, mid-delivery."""

from coolmom import lines


def test_targeted_lines_all_take_a_mention():
    for line in lines.MOTIVATION_TARGETED:
        assert "{mention}" in line
        assert "@somebody" in line.format(mention="@somebody")


def test_join_lines_all_take_a_mention():
    for line in lines.JOIN:
        assert "{mention}" in line
        assert "@somebody" in line.format(mention="@somebody")


def test_leave_lines_all_take_a_name():
    for line in lines.LEAVE:
        assert "{name}" in line
        assert "somebody" in line.format(name="somebody")


def test_general_lines_have_no_placeholders():
    for line in lines.MOTIVATION_GENERAL:
        assert line.format() == line


def test_motivation_with_and_without_mention():
    assert "@somebody" in lines.motivation("@somebody")
    assert lines.motivation(None) in lines.MOTIVATION_GENERAL


def test_callout_prefixes_mention():
    assert lines.callout("@melissa", "get off Twitter") == "@melissa, get off Twitter"
