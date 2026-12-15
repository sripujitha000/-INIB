
import unittest
from unittest.mock import patch
from voice_assistant import VoiceAssistant


class TestVoiceAssistant(unittest.TestCase):

    def setUp(self):
        self.assistant = VoiceAssistant()

        # Avoid actual audio output during tests
        self.assistant.speak = lambda text: None

    def test_hello_command(self):
        self.assertTrue(
            self.assistant.process_command("hello")
        )

    def test_time_command(self):
        self.assertTrue(
            self.assistant.process_command("what is the time")
        )

    def test_date_command(self):
        self.assertTrue(
            self.assistant.process_command("what is the date")
        )

    def test_unknown_command(self):
        self.assertTrue(
            self.assistant.process_command("unknown command")
        )

    def test_exit_command(self):
        self.assertFalse(
            self.assistant.process_command("stop")
        )

    @patch.object(VoiceAssistant, "weather")
    def test_weather_command(self, mock_weather):
        self.assistant.process_command("weather in Hyderabad")
        mock_weather.assert_called_once_with("hyderabad")

    @patch.object(VoiceAssistant, "web_search")
    def test_search_command(self, mock_search):
        self.assistant.process_command("search for Python")
        mock_search.assert_called_once_with("python")


if __name__ == "__main__":
    unittest.main()
