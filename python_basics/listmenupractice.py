list1=[42,12,46,32,92,32]

while True:
    print("LIST OPERATIONS")
    print("1. Append an element")
    print("2. Insert an element")
    print("3. Append a list to a given list")
    print("4. Modify existing element")
    print("5. Delete the existing element from its position")
    print("6. Delete the existing element with the given value")
    print("7. Sort the list in ascending order")
    print("8. Sort in the descending order")
    print("9. Display the list")
    print("10. Exit")

    option=int(input("Enter an option: "))
    if(option==1):
        element=int(input("Enter element to append: "))
        list1.append(element)
    elif(option==2):
        element,pos=map(int,input("Enter element and position: ").split())
        list1.insert(pos,element)
    elif(option==3):
        list2=list(map(int,input("Enter the elements for list2: ").split()))
        list1.extend(list2)
    elif(option==4):
        pos=int(input("Enter the position to modify: "))
        ele=int(input("Enter the new element: "))
        list1[pos]=ele
    elif(option==5):
        pos=int(input("Enter the position to delete: "))
        del list1[pos]
    elif(option==6):
        ele=int(input("Enter the element to delete: "))
        list1.remove(ele)
    elif(option==7):
        list1.sort()
    elif(option==8):
        list1.sort(reverse=True)
    elif(option==9):
        print(list1)
    elif(option==10):
        break
    else:
        print("Invalid option")