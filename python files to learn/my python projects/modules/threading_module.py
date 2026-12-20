import threading
import time
# import requests
# from tqdm import tqdm

def func(second):
    print("sleeping for ", second, " seconds" )
    time.sleep(second)
    return second

time1 = time.perf_counter()
# print(func(4))
# print(func(3))
# print(func(2))

thread1 = threading.Thread(target=func, args=(4,))
thread2 = threading.Thread(target=func, args=(3,))
thread3 = threading.Thread(target=func, args=(2,))

print(thread1.start())
print(thread2.start())
print(thread3.start())

thread1.join()
thread2.join()
thread3.join()


time2 = time.perf_counter()
print(time2 - time1)

