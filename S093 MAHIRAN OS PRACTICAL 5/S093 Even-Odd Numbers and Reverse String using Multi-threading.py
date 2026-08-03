# ==========================================
# Name      : Mahiran Karotiya
# Roll No.  : S093
# Practical : Multi-threading
# Aim: Print Even-Odd numbers and
#      Reverse a String using threads.
# ==========================================

import threading

def even_odd():
    print("Even Numbers:")
    for i in range(1, 11):
        if i % 2 == 0:
            print(i, end=" ")

    print("\nOdd Numbers:")
    for i in range(1, 11):
        if i % 2 != 0:
            print(i, end=" ")

    print()

def reverse_string():
    text = "Mahiran Karotiya"
    print("\nOriginal String :", text)
    print("Reversed String :", text[::-1])

print("===================================")
print("Name     : Mahiran Karotiya")
print("Roll No. : S093")
print("===================================")

t1 = threading.Thread(target=even_odd)
t2 = threading.Thread(target=reverse_string)

t1.start()
t2.start()

t1.join()
t2.join()

print("\nAll threads completed.")
