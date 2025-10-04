#Main function
def sum_elements(list):
    total = 0
    for i in list:
        total += i
    return total
    
the_list = [1,2,3,4,8]
print (sum_elements(the_list))

#Big-O-Notation: O(n) n = list size
#The runtime of sum_elements() will increase linearly (O(n)) depending on the size of the list.
