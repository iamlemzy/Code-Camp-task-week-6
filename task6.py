
# integration challenge
import random as ra
import math
import mymath
import datetime as dt
from datetime import timedelta


nums_10 = [ra.randint(1,100) for _ in range(10)]


print(nums_10)

print(sum(nums_10))
print(min(nums_10))
print(max(nums_10))
print(mymath.avr_num(nums_10))

today = dt.date.today()

print(today.strftime("%A"))
for i in nums_10:
    print(math.sqrt(i))
    print(f"Todays date is {today} and number {i}days added to today is {today + timedelta(days=i)}")

    