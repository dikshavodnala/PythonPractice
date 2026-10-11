import threading
import time
from concurrent.futures import ThreadPoolExecutor

def func(seconds):
    print(f"sleeping for {seconds} seconds")
    time.sleep(seconds)
    return seconds

# time1 = time.perf_counter()
# #normal code
# # func(4)
# # func(2)
# # func(1)
# # time2 = time.perf_counter()
# # print(time2-time1)


# #same code using Threads (all the threads will run concurrently)
# t1 = threading.Thread(target=func,args=[4])
# t2 = threading.Thread(target=func,args=[2])
# t3 = threading.Thread(target=func,args=[1])

# t1.start()
# t2.start()
# t3.start()

# #ending the threads
# t1.join()
# t2.join()
# t3.join()

# time2 = time.perf_counter()
# print(time2-time1)

def main():
    time1 = time.perf_counter()

    #same code using Threads (all the threads will run concurrently)
    t1 = threading.Thread(target=func,args=[4])
    t2 = threading.Thread(target=func,args=[2])
    t3 = threading.Thread(target=func,args=[1])

    t1.start()
    t2.start()
    t3.start()

    #ending the threads
    t1.join()
    t2.join()
    t3.join()

    time2 = time.perf_counter()
    print(time2-time1)

# The ThreadPoolExecutor in Python is used to manage a pool of worker threads for running tasks concurrently, 
# primarily to improve performance in I/O-bound operations like network requests or file access
def poolingDemo():
    with ThreadPoolExecutor() as executor:
        # future1 = executor.submit(func,3)
        # future2 = executor.submit(func,2)
        # future3 = executor.submit(func,4)
        # print(future1.result())
        # print(future2.result())
        # print(future3.result())
        l=[3,5,1,2]
        results = executor.map(func,l)
        for result in results:
            print(result)


poolingDemo()

