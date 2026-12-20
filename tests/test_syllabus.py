import pytest

from syllabus import GUIDE_TEMPLATES, build_user_message, guide_prompt, subjects, syllabus_dict, unit_topics


def test_every_subject_has_five_units():
    assert set(subjects) == set(syllabus_dict)
    for subject in subjects:
        assert len(syllabus_dict[subject]) == 5, subject


def test_every_guide_renders_for_every_unit():
    for subject in subjects:
        for unit in syllabus_dict[subject]:
            for guide in GUIDE_TEMPLATES:
                text = guide_prompt(guide, subject, unit)
                assert "{" not in text and "}" not in text


def test_guide_prompt_includes_unit_topics():
    subject = "Operating Systems (OS)"
    text = guide_prompt("5. Provide Examples", subject, "Unit III")
    assert "Peterson's solution" in text


def test_user_message_grounds_question_in_syllabus():
    subject = "Data Communication and Networking (DCN)"
    msg = build_user_message(subject, "UNIT-III", "  Explain CRC with an example  ")
    assert msg.startswith(f"Subject: {subject}\nUnit: UNIT-III\n")
    assert unit_topics(subject, "UNIT-III") in msg
    assert msg.endswith("Explain CRC with an example")


def test_empty_question_rejected():
    with pytest.raises(ValueError):
        build_user_message(subjects[0], next(iter(syllabus_dict[subjects[0]])), "   ")


def test_unknown_unit_raises():
    with pytest.raises(KeyError):
        unit_topics(subjects[0], "Unit IX")
