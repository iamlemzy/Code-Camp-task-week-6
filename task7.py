
# game simulation using modulus
import random as ra
import mymath
import math
import datetime as dt
now = dt.datetime.now()
td_date = dt.date.today()

roll1 = [ra.randint(1,6) for _ in range(10)]
roll2 =  [ra.randint(1,6) for _ in range(10)]

print(f" first roll of {roll1} was generated {td_date} at {now.strftime("%H-%M-%S")}") # question 4 integrated here
      
print(f"Second roll of {roll2} was generated {td_date} at {now.strftime("%H-%M-%S")}") # question 4 integrated here

roll_cal1 = sum(roll1)
roll_cal2 = sum(roll2)
total_sum = roll_cal1 + roll_cal2
roll_average = mymath.avr_num(roll1)
roll_average2 = mymath.avr_num(roll2)
print(f" the sum of roll1   {roll_cal1}  and roll2 {roll_cal2} is {total_sum})")
print(f" The average of roll1 is {roll_average} and roll2 is {roll_average2}")

# # 5 square of total sum 
print(f"the square root of the total sum roll1 is {math.sqrt(roll_cal1):.4g}")
print(f"The square root of the total sum roll2 is  {math.sqrt(roll_cal2):.4g}")