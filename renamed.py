import threading
import time

def square(num):
    print(f"Square: {num*num}")
    print('thread of square is running')
    time.sleep(1)

def cube(num):
    print(f"Cube: {num*num*num}")
    print('thread of cube is running')
    time.sleep(1)

t1 = threading.Thread(target=square, args=(4,))
t2 = threading.Thread(target=cube, args=(4,))

t1.start()
t2.start()
t1.join()
t2.join()

print("Done!")