import time
def funwhile():
    i = 0
    while i < 50000:
        print(i)
        i += 1
def funfor():
    for i in range(50000):
        print(i)



timefor = time.time()
funfor()
forl = time.time() - timefor

timewhile = time.time()
funwhile()
whilel = time.time() - timewhile

print(f"time taken to execute for loop is {forl}")
print(f"time taken to execute while loop is {whilel}")
time.sleep(6)
