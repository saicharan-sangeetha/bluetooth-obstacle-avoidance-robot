import unittest
from src.controller import Mode, decide


class TestController(unittest.TestCase):
    def test_auto(self):
        self.assertEqual(decide(Mode.AUTO, True), "turn")
        self.assertEqual(decide(Mode.AUTO, False, "left"), "forward")
        self.assertEqual(decide(Mode.AUTO, None), "stop")

    def test_override(self):
        self.assertEqual(decide(Mode.MANUAL, True, "right"), "right")
        self.assertEqual(decide(Mode.MANUAL, False, "left"), "left")

    def test_no_stale_command(self):
        self.assertEqual(decide(Mode.MANUAL, False, "forward"), "forward")
        for command in (None, "", "invalid"):
            self.assertEqual(decide(Mode.MANUAL, False, command), "stop")

    def test_bad_mode(self):
        self.assertEqual(decide(None, False), "stop")
