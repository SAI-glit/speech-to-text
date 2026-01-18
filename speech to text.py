import speech_recognition as sr # type: ignore
def Listen():
	r = sr.Recognizer()
	with sr.Microphone() as source:
		print("Say something!")
		r.pause_threshold = 1
		audio = r.listen(source, timeout=5, phrase_time_limit=15)

	try:
		print("Recognising ... ")
		query = r.recognize_google(audio, language="en")
		query = str(query).lower()
		return query
	except sr.UnknownValueError:
		print("Could not understand audio")
		return
	except sr.RequestError as e:
		print("Error Occurred; {0}".format(e))
		return
	except Exception as e:
		print(f"Unexpected Error: {e}")
		return

print(Listen())









