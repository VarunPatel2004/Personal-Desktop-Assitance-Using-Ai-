import speech_recognition
import pyttsx3
import pywhatkit
import wikipedia
import webbrowser


def takeCommand():
    r = speech_recognition.Recognizer()
    with speech_recognition.Microphone() as source:
        print("Listening.....")
        r.pause_threshold = 1
        r.energy_threshold = 300
        audio = r.listen(source,0,4)
    try:
        print("Understanding..")
        request = r.recognize_google(audio,language='en-in')
        print(f"You Said: {request}\n")
    except Exception as e:
        print("Say that again")
        return "None"
    return request

query = takeCommand().lower()

engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
engine.setProperty("rate",170)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def searchGoogle(request):
    if "google" in request:
        import wikipedia as googleScrap
        request = request.replace("jarvis", "")
        request = request.replace("google search", "")
        request = request.replace("google", "")
        speak("This is what I found on google")

        try:
            pywhatkit.search(request)
            result = googleScrap.summary(request, 1)
            speak(result)

        except:
            speak("No speakable output available")

def searchYoutube(request):
    if "youtube" in request:
        speak("This is what I found for your search!")
        request = request.replace("youtube search", "")
        request = request.replace("youtube", "")
        request = request.replace("jarvis", "")
        web  = "https://www.youtube.com/results?search_query="+request
        webbrowser.open(web)
        pywhatkit.playonyt(request)
        speak("Done,")

def searchWikipedia(request):
    if "wikipedia" in request:
        speak("Searching from wikipedia....")
        request = request.replace("wikipedia", "")
        request = request.replace("search wikipedia", "")
        request = request.replace("jarvis", "")
        results = wikipedia.summary(request, sentences = 2)
        speak("According to wikipedia..")
        print(results)
        speak(results)