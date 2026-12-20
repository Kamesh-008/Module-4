
list1 = [10, 20, 30, 40]


try:
    element = list1[5]
    print("Element at index 5 is:", element)
except IndexError:
    print("You're out of list range")