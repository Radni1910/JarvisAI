import speech_recognition as sr
import win32com.client
import webbrowser
from config import OPENAI_API_KEY
from openai import OpenAI, RateLimitError

# 🔑 OpenAI Client (put your API key here OR use environment variable)
client = OpenAI(api_key=OPENAI_API_KEY)


speaker = win32com.client.Dispatch("SAPI.SpVoice")

def say(text):
    speaker.Speak(text)

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio, language="en-IN")
        command = command.lower()
        print("User said:", command)
        return command
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        say("Network error")
        return ""

# 🤖 AI RESPONSE FUNCTION (WITH RATE LIMIT HANDLING)
def ask_ai(prompt):
    try:
        response = client.responses.create(
            model="gpt-4.1-mini",
            input=prompt
        )
        return response.output[0].content[0].text
    except RateLimitError:
        return "My API quota is exhausted. Please add billing."
    except Exception as e:
        print("AI ERROR:", e)
        return "Sorry, I could not respond."

if __name__ == "__main__":
    say("Hello, I am Jarvis A I")

    sites = [
        ("youtube", "https://www.youtube.com"),
        ("google", "https://www.google.com"),
        ("wikipedia", "https://www.wikipedia.org"),
    ]

    while True:
        query = takeCommand()

        if not query:
            continue

        #  EXIT
        if "exit" in query or "stop" in query:
            say("Goodbye")
            break

        #  OPEN WEBSITES
        opened = False
        for name, url in sites:
            if "open" in query and name in query:
                say(f"Opening {name}")
                webbrowser.open(url)
                opened = True
                break

        if opened:
            continue

        say("Thinking")
        answer = ask_ai(query)
        print("AI:", answer)
        say(answer)
