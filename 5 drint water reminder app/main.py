import time
from plyer import notification
while True:
    print("please sip some water!")
    notification.notify(title="please drink some water", message = "you need to drint some water")
    time.sleep(60*60)
