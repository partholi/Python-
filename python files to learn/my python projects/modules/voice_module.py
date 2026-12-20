# import pyttsx3
# import pyttsx3 as voice



# # for name in lis:
# #     voice.speak("BigQuery Machine Learning (BigQuery ML) enables users to create and execute machine learning models in BigQuery using SQL queries. The goal is to democratise machine learning by enabling SQL practitioners to build models using their existing tools and to increase development speed by eliminating the need for data movement.")

# # x = voice.init()
# # voices = x.getProperty("voices")
# # x.setProperty("voice",voices[1].id)

# # x.say("BigQuery Machine Learning (BigQuery ML) enables users to create and execute machine learning models in BigQuery using SQL queries. The goal is to democratise machine learning by enabling SQL practitioners to build models using their existing tools and to increase development speed by eliminating the need for data movement.")

# # x.runAndWait()
# # x.stop()

# lis = [ "rohan" , "manish" , "john" , "sachin" , "ritiK"]
# engine = pyttsx3.init()
# voices = engine.getProperty('voices')
# # engine.setProperty('voice', voices[0].id)
# engine.setProperty('voice', voices[1].id)

# for name in lis:
#     engine.say(f"Hello {name} how are you doing.")
#     engine.runAndWait()
# rate = engine.getProperty("rate")
# engine.say("Hello World!")
# engine.runAndWait()
# engine.say(f'My current speaking rate is {rate}' )
# engine.runAndWait()
# engine.stop()



import pyttsx3

engine = pyttsx3.init()

voices = engine.getProperty("voices") or []
if len(voices) > 1:
    engine.setProperty("voice", voices[1].id)
elif voices:
    engine.setProperty("voice", voices[0].id)

rate = engine.getProperty("rate")
names = ["Rohan", "Alex"]  # replace with your actual `lis`

for name in names:
    engine.say(f"Hello {name}, how are you doing.")

engine.say("Hello World!")
engine.say(f"My current speaking rate is {rate}")

engine.runAndWait()