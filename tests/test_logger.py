import json

from app import logger as test_module


def test_logger_configuration(capsys):
    previous_messages = []
    test_module.L.add(previous_messages.append)
    try:
        test_module.configure_logging()
        capsys.readouterr()

        test_module.L.info("test message")

        assert previous_messages == []
        lines = capsys.readouterr().err.splitlines()
        assert len(lines) == 1
        assert json.loads(lines[0])["message"] == "test message"
    finally:
        test_module.L.remove()
