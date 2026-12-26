# daemon thread -- woh thread jo main thread ke execute hone ke baad stop ho jaye
# non daemon thread -- woh thread jo main thread ke execute ho jane ke baad v chalte rahe


import threading
import time


def logging_system_status():
    while True:
        print("System is healthy");
        time.sleep(1);



thread1 = threading.Thread(target=logging_system_status, daemon=True);


thread1.start();

# this is main tread where program is executing
time.sleep(3); # here we block the main tread and after 3 second main thread runs
print("Main thread execution done");
