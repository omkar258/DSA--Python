def main():
    # Create a sample list
    my_list = [1, 2, 3, 4, 5]
    print("Original List:", my_list)
    
    # Append an element to the list
    my_list.append(6)
    print("After appending 6:", my_list)
    
    # Insert an element at a specific index
    my_list.insert(2, 7)
    print("After inserting 7 at index 2:", my_list)
    
    # Remove an element from the list
    my_list.remove(3)
    print("After removing 3:", my_list)
    
    # Pop an element from the list
    popped_element = my_list.pop()
    print("Popped element:", popped_element)
    print("After popping last element:", my_list)
    
    # Extend the list with another list
    another_list = [8, 9, 10]
    my_list.extend(another_list)
    print("After extending with [8, 9, 10]:", my_list)
    
    # Find index of an element
    index_of_4 = my_list.index(4)
    print("Index of 4:", index_of_4)
    
    # Count occurrences of an element
    count_of_5 = my_list.count(5)
    print("Count of 5:", count_of_5)
    
    # Reverse the list
    my_list.reverse()
    print("Reversed List:", my_list)
    
    # Sort the list
    my_list.sort()
    print("Sorted List:", my_list)
    
    # Clear the list
    my_list.clear()
    print("After clearing the list:", my_list)


if __name__ == "__main__":
    main()
