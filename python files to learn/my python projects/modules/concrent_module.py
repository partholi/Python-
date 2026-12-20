from concurrent.futures import ThreadPoolExecutor
import threading
import time

import threading
import time

def func(seconds):
    print("sleeping for ", seconds , " seconds" )
    time.sleep(seconds)
    return seconds
#
# time1 = time.perf_counter()
# # normal method of executing functions
# # print(func(4))
# # print(func(3))
# # print(func(2))
#
# # function executing using threading
# thread1 = threading.Thread(target=func , args = [4])
# thread2 = threading.Thread(target=func , args = [3])
# thread3 = threading.Thread(target=func , args = [2])
#
# print(thread1.start())
# print(thread2.start())
# print(thread3.start())
#
# thread1.join()
# thread2.join()
# thread3.join()

#function executing using thread pooling executer
def demo_of_threadpoolingexecuter():
    with ThreadPoolExecutor() as executor:
        t1 =time.perf_counter()
        lis = [1,2,3,4,5]
        # future1 = executor.submit(func , 4)
        # future2 = executor.submit(func , 3)
        # future3 = executor.submit(func , 2)
        # t2 = time.perf_counter()
        #
        # print(future1.result())
        # print(future2.result())
        # print(future3.result())
        results = executor.map(func , lis)
        for result in results:
            print(result)


        t2 = time.perf_counter()
        print(t2-t1)
    return 0

demo_of_threadpoolingexecuter()



