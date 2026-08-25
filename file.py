print("  [10, 20, 30]  head:", [10, 20, 30][0], "  tail:", [10, 20, 30][1:])
print("  [5, 10, 25]  head:", [5, 10, 25][0], "  tail:", [5, 10, 25][1:])

lst = [int(x) for x in input("Enter 3 numbers seperated by spacees: ").split()]
guess = input("What is the head of " + str(lst) + "? ")
input("Head is lst[0] tail is lst[1:].  Press Enter ")
print("  head:", lst[0], "  your guess:", guess)

def list_sum(lst):
    if lst == []:
        return 0
    return lst[0] + list_sum(lst[1:])
input("Resursive sum - add head to sum of trail untill empty.  Press Enter ")
print("  lest_sum([1, 2, 3]) =", list_sum([1, 2, 3])) 
print("  lest_sum([4, 5, 6]) =", list_sum([4, 5, 6]))

lst = [int(x) for x in input("Enter 4 numbers seperated by spaces: ").split()]
guess = input("What does the sum of " + str(lst) + "? ")
input("list_sum adds head to list_sum(trail) untill the list is empty.  Press Enter")
print("  sum:", list_sum(lst), " your guess:", guess)