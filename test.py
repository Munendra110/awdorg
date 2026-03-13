import pyttsx3

engine = pyttsx3.init()

# 🔹 Speed kam karo
engine.setProperty('rate', 130)   # try 120–140

# 🔹 Volume full but soft
engine.setProperty('volume', 1.0)  # 0.0 to 1.0

# 🔹 Female / sweet voice select karo
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # usually female

engine.say("Namaste, ravi bhai. Kya meri awaaz theek lag rahi hai?")
engine.runAndWait()
