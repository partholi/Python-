import functools
import time

@functools.lru_cache(maxsize=None)
def f(n):
    time.sleep(2)
    return n*10

print(f(1))
print("done for 1")
print(f(2))
print("done for 2")
print(f(3))
print("done for 3")
print(f(1))
print("done for 1")
print(f(2))
print("done for 2")
print(f(3))
print("done for 3")
print(f(8))
print("done for 8")