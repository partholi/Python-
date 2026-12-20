import time
from datetime import datetime
import pyttsx3 as voice

voice_reminder = voice.init()

set_reminder = input("Do you want to set a water reminder (only yes or no) : ")
reminder_time = input("Enter timer format is (Hours/Minutes/Seconds) : ")

time_object = datetime.strptime(reminder_time, "%H:%M:%S")
hours = int(time_object.hour)
minutes = int(time_object.minute)
seconds = int(time_object.second)

total_time = (hours * 60 *60 ) + (minutes * 60) + seconds

while True:
    time.sleep(total_time)

    for i in range(10):
        voice_reminder.say("please drink your water ")
        voice_reminder.runAndWait()
    want_another = input("yes if you want to set another reminder yes or no : ")
    if want_another.lower == "yes":
        continue
    elif want_another.lower() == "no":
        break

