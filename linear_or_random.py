import numpy
import random
import matplotlib.pyplot as plt

#create a sorted list
def test_list(volume):
    sorted_list = []
    for number in range(0, volume):
        sorted_list.append(number)
        number += 1
    return sorted_list

#linear search function
def linear_search(sorted_list, target):
    Num_tries = 0
    for i in range(0, len(sorted_list)):
        Num_tries += 1
        if target == sorted_list[i]:
            return (Num_tries)
        else:
            i += 1

#random search function
def random_search(sorted_list, target):
    Num_tries = 0
    sorted_list1 = sorted_list[:]
    for i in range(0, len(sorted_list)):
        Num_tries += 1
        try_value = random.choice(sorted_list1)
        if target == try_value:
            return Num_tries
        else:
            sorted_list1.remove(try_value)




#generate data
theList = test_list(10000)
triesRandom = []
triesLinear = []

for i in range(0,10000):
    target = random.choice(theList)
    triesLinear.append(linear_search(theList, target))
    triesRandom.append(random_search(theList, target))
    pass
#print out the distribution graph
plt.hist(triesRandom, bins=10000, density=True, alpha=0.6, color='skyblue', edgecolor='black')

plt.title("Distribution of random search")
plt.xlabel("Tries")
plt.ylabel("Density")
plt.savefig("/home/david/Desktop/Projects/Random_distribution.png")

plt.hist(triesLinear, bins=10000, density=True, alpha=0.6, color='skyblue', edgecolor='black')

plt.title("Distribution of linear search")
plt.xlabel("Tries")
plt.ylabel("Density")
plt.savefig("/home/david/Desktop/Projects/Linear_distribution.png")


