import threading
import time

class Dat:

 def m1():
    for i in range(6):
        print("t1:", i)
        time.sleep(1)

 def m2():
    for i in range(6):
        print("t2:", i)
        time.sleep(1)

d = Dat

t1 = threading.Thread(target= d.m1)
t2 = threading.Thread(target= d.m2)

t1.start()
t2.start()

t1.join()
t2.join()

print("Execution completed")