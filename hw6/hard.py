#Main function
def find_max_diff(list):
    diff_list = []
    for i in list:
        for j in list:
            diff = i - j
            diff_list.append(diff)
    max_diff = 0
    for i in diff_list:
        if (i > max_diff):
            max_diff = i
    return max_diff


the_list = [2,3,4,8,100]
print (find_max_diff(the_list))

#Big-O-Notation: O(n^2 + n) n = list size
# The runtime of find_max_diff() will increase polynormaly (O(n^2+n)) depending on the size of the list. The list runs 2 for loops
# for the first part to calculate the differences, then runs through another for loop to find the largest one.

#alt method
def alt_find_max_diff(list):
    max = list[0]
    min = list[0]
    for i in list:
        if (i > max):
            max = i
        elif (i < min):
            min = i
    return max - min

alt_the_list = [1,2,3,4,8]
print (alt_find_max_diff(alt_the_list))

#Big-O-Notation: O(n) n = list size
# Another way to find the largest difference. Just take the largest and smallest numbers in the list and take the difference.
# The runtime of find_max_diff() will increase linearly (O(n)) depending on the size of the list. This version is more efficient
# because it only has to go though the list once.