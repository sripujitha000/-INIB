
import speech_recognition as sr
import pyttsx3
import requests
import webbrowser
import datetime
import threading
import os
import wolframalpha


class VoiceAssistant:

    def __init__(self):
        self.engine = pyttsx3.init()
        self.recognizer = sr.Recognizer()
        self.wolfram_client = None

        # Optional WolframAlpha API integration
        app_id = os.getenv("WOLFRAMALPHA_APP_ID")

        if app_id:
            self.wolfram_client = wolframalpha.Client(app_id)

    # TEXT TO SPEECH
    def speak(self, text):
        print("Assistant:", text)
        self.engine.say(text)
        self.engine.runAndWait()

    # SPEECH RECOGNITION
    def listen(self):
        try:
            with sr.Microphone() as source:
                print("\nListening...")
                self.recognizer.adjust_for_ambient_noise(
                    source, duration=0.5
                )

                audio = self.recognizer.listen(
                    source, timeout=5, phrase_time_limit=8
                )

            command = self.recognizer.recognize_google(
                audio
            ).lower()

            print("You:", command)
            return command

        except sr.WaitTimeoutError:
            self.speak("I did not hear anything.")
        except sr.UnknownValueError:
            self.speak("Sorry, I could not understand.")
        except sr.RequestError:
            self.speak("Speech recognition service is unavailable.")
        except OSError:
            self.speak("Microphone is unavailable.")

        return ""

    # WEATHER UPDATE
    def weather(self, city):
        try:
            geo_url = "https://geocoding-api.open-meteo.com/v1/search"

            geo_response = requests.get(
                geo_url,
                params={"name": city, "count": 1},
                timeout=10
            )
            geo_response.raise_for_status()

            locations = geo_response.json().get("results", [])

            if not locations:
                self.speak("City not found.")
                return

            location = locations[0]

            weather_url = "https://api.open-meteo.com/v1/forecast"

            response = requests.get(
                weather_url,
                params={
                    "latitude": location["latitude"],
                    "longitude": location["longitude"],
                    "current": "temperature_2m,relative_humidity_2m,weather_code"
                },
                timeout=10
            )
            response.raise_for_status()

            current = response.json()["current"]

            temperature = current["temperature_2m"]
            humidity = current["relative_humidity_2m"]

            self.speak(
                f"The temperature in {location['name']} is "
                f"{temperature} degrees Celsius. "
                f"Humidity is {humidity} percent."
            )

        except requests.RequestException:
            self.speak("Unable to retrieve weather information.")
        except (KeyError, IndexError, TypeError, ValueError):
            self.speak("Weather information is unavailable.")

    # WEB SEARCH
    def web_search(self, query):
        if not query.strip():
            self.speak("Please provide a search topic.")
            return

        url = "https://www.google.com/search"

        webbrowser.open(
            url + "?q=" + requests.utils.quote(query)
        )

        self.speak(f"Searching the web for {query}.")

    # SCHEDULE REMINDER
    def schedule_reminder(self, command):
        try:
            parts = command.split(" to ", 1)

            if len(parts) != 2:
                self.speak(
                    "Please say: remind me in 2 minutes to study."
                )
                return

            before, task = parts

            words = before.split()
            minutes_index = words.index("in") + 1
            minutes = int(words[minutes_index])

            if minutes <= 0 or minutes > 1440:
                raise ValueError("Invalid reminder time")

            if not task.strip():
                self.speak("Please specify a reminder task.")
                return

            timer = threading.Timer(
                minutes * 60,
                self.speak,
                args=[f"Reminder: {task}"]
            )

            timer.daemon = True
            timer.start()

            self.speak(
                f"Reminder scheduled in {minutes} minutes "
                f"for {task}."
            )

        except (ValueError, IndexError):
            self.speak(
                "Invalid reminder. "
                "Try saying remind me in 2 minutes to study."
            )

    # WOLFRAM ALPHA
    def ask_wolfram(self, question):
        if not self.wolfram_client:
            self.speak(
                "Wolfram Alpha API is not configured."
            )
            return

        try:
            result = self.wolfram_client.query(question)
            answer = next(
                result.results
            ).text

            self.speak(answer)

        except Exception:
            self.speak("I could not find an answer.")

    # COMMAND PROCESSING
    def process_command(self, command):

        command = command.lower().strip()

        if not command:
            return True

        if command in ["exit", "quit", "stop", "goodbye"]:
            self.speak("Goodbye! Have a nice day.")
            return False

        elif "hello" in command or "hi" == command:
            self.speak("Hello! How can I help you?")

        elif "time" in command:
            current_time = datetime.datetime.now().strftime(
                "%I:%M %p"
            )
            self.speak(f"The current time is {current_time}")

        elif "date" in command:
            current_date = datetime.date.today().strftime(
                "%d %B %Y"
            )
            self.speak(f"Today's date is {current_date}")

        elif command.startswith("weather in "):
            city = command.replace("weather in ", "", 1)
            self.weather(city)

        elif command.startswith("search for "):
            query = command.replace("search for ", "", 1)
            self.web_search(query)

        elif command.startswith("remind me in "):
            self.schedule_reminder(command)

        elif command.startswith("calculate ") or command.startswith("what is "):
            self.ask_wolfram(command)

        elif "how are you" in command:
            self.speak("I am doing well. Thank you!")

        elif "your name" in command:
            self.speak("I am your Python voice assistant.")

        else:
            self.speak(
                "Sorry, I don't know that command yet."
            )

        return True

    # START ASSISTANT
    def run(self):
        self.speak(
            "Hello! Your voice assistant is ready. "
            "Say stop to exit."
        )

        running = True

        while running:
            command = self.listen()
            running = self.process_command(command)


if __name__ == "__main__":
    assistant = VoiceAssistant()
    assistant.run()
