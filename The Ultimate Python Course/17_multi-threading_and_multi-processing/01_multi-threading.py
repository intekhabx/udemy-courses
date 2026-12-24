import threading
import time


def order_chai(name):
    print(f"{name} is ordering chai");
    time.sleep(3)
    print("Chai order DONE")


def brew_chai():
    print("chai is brewing");
    time.sleep(2)
    print("Chai brew DONE")





start = time.time();

thread1 = threading.Thread(target=order_chai, args=("Rohan",));
thread2 = threading.Thread(target=brew_chai);

thread1.start();
thread2.start();

# wait for both to finish
thread1.join();
thread2.join();

# threading takes 3 second to run both function


# order_chai(); #normal function call
# brew_chai(); #normal function call
# normal call takes 5 second to run both function


end = time.time();

print("Total time taken: ", end-start);
