# ==========================================
# Name      : Mahiran Karotiya
# Roll No.  : S093
# Practical : Multi-threading and Fibonacci Generation
# Aim: Implement multi-threading to generate
#      Fibonacci sequence using thread pooling.
# ==========================================

import threading
from concurrent.futures import ThreadPoolExecutor

# Shared variable
completed_tasks = 0
lock = threading.Lock()

# Function to generate Fibonacci series
def fibonacci(n):
    global completed_tasks

    a, b = 0, 1
    print(f"\nThread: {threading.current_thread().name}")
    print("Fibonacci Series:", end=" ")

    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b

    print()

    # Thread-safe update
    with lock:
        completed_tasks += 1


def main():
    global completed_tasks

    # Student Details
    print("=====================================")
    print("      PRACTICAL - MULTI THREADING")
    print("=====================================")
    print("Name     : Mahiran Karotiya")
    print("Roll No. : S093")
    print("=====================================")

    # Thread Pool
    with ThreadPoolExecutor(max_workers=3) as executor:
        executor.submit(fibonacci, 10)
        executor.submit(fibonacci, 15)
        executor.submit(fibonacci, 8)

    print("\n=====================================")
    print("All Fibonacci tasks completed.")
    print("Completed Tasks:", completed_tasks)
    print("=====================================")


if __name__ == "__main__":
    main()
