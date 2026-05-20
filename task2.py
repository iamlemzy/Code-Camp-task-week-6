
import random as ra
ran_gen = ra.randint(1, 100)
ran_gen2 = ra.randint(0,1)
print(ran_gen)
print(float(ran_gen2))

  # 4.selecting random item
list_1 = ["Python", "Java", "C++", "Javascript"]
ran_select = ra.choice(list_1)
print(ran_select)

# 5. shuffle
shf_list = [10, 20, 30, 40, 50]
shuff = ra.shuffle(shf_list)
print(shf_list)

# 6. generate 5 random numbers
ran_list = []

nums_5 = [ra.randint(10,50) for _ in range(5)]

  
ran_list.append(nums_5)
  
print(ran_list)