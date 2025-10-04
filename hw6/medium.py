#Main function
def find_2nd_largest(list):
    largest = 0
    largest_index = 0
    for i in range(0, len(list) - 1, 1):
        if (list[i] > largest):
            largest = list[i]
            largest_index = i
    list.pop(largest_index)
    largest = 0
    for i in list:
        if (i > largest):
            largest = i
    return largest


the_list = [1,2,3,55,4,8,95,16,52]
print (find_2nd_largest(the_list))

#Big-O-Notation: O(2n) (Or more specificaly O(n+n-1)) n = list size
# The runtime of sum_elements() will increase linearly (O(n+n-1)) depending on the size of the list. The function will 
# run through the list once, remove an element, and then go through the list again. 