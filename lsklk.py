import pyttsx3

engine = pyttsx3.init("sapi5")

for v in engine.getProperty("voices"):
    print(f"Name: {v.name} | ID: {v.id}")