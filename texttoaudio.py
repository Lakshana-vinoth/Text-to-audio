from gtts import gTTS   #gtts-Google text to speech 
texts= "hi,how are you"
tts=gTTS(text=texts)
tts.save("sample.mp3")
print("output saved as audio.mp3")