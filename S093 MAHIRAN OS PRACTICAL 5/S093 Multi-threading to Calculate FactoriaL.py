# ==========================================
# Name      : Mahiran Karotiya
# Roll No.  : S093
# Practical : Multi-threading
# Aim: Calculate factorial of different
#      numbers using multiple threads.
# ==========================================

import threading
import math

def factorial(num):
    print(f"Factorial of {num} = {math.factorial(num)}")

print("===================================")
print("Name     : Mahiran Karotiya")
print("Roll No. : S093")
print("===================================")

numbers = [5, 7, 10]

threads = []

for n in numbers:
    t = threading.Thread(target=factorial, args=(n,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("\nAll threads completed.")
