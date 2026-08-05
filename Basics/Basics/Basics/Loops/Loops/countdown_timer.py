import time

count = 5

print("Countdown Timer")

while count > 0:
    print(count)
    time.sleep(1)
    count -= 1

print("Time's up!")
