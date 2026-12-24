from multiprocessing import Process
import time


def order_chai():
    print("Chai is ordering");
    time.sleep(2)
    print("Chat order DONE")


def brew_chai():
    print("chai is brewing");
    time.sleep(3)
    print("Chai brew DONE")





# PROCESS takes 3 second to run both function
if __name__ == "__main__":
    start = time.time();
    
    process1 = Process(target=order_chai);
    process2 = Process(target=brew_chai)

    process1.start();
    process2.start();

    process1.join();
    process2.join();
    
    end = time.time();

    print("Total time taken: ", end-start);


# normal call takes 5 second to run both function
# start = time.time();
# order_chai();
# brew_chai();
# end = time.time();
# print("Total time taken: ", end-start);



