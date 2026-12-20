from streamlit.testing.v1 import AppTest


def test_app_renders_and_switches_unit_without_calling_the_api():
    at = AppTest.from_file("../syllabus_bot.py", default_timeout=30).run()
    assert not at.exception
    assert at.title[0].value == "AI Syllabus Bot 🤖"

    at.radio[0].set_value("Operating Systems (OS)").run()
    at.radio[1].set_value("Unit III").run()
    at.radio[2].set_value("5. Provide Examples").run()
    assert not at.exception
    assert "Peterson's solution" in at.text_area[0].value
