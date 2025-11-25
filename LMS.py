book_list=[]
student_list=[]
issued_list=[]
while True:
    print("========== LIBRARY MANAGEMENT SYSTEM ==========")
    print("1. Add Book        2. Issue Book      3. Return Book")
    print("4. View Books      5. Issued Books    6. Search Book")
    print("7. Fine Calculator 8. Quit")
    choice=int(input("choose a number to perform action:"))
    if choice==1:
        student_name=input("Enter your name")
        book_name=input("Enter the book name you want to add: ")
        student_list.append(student_name)
        book_list.append(book_name)
    elif choice==2:
        issue_book=input("Enter name of book want to take: ")
        if issue_book in book_list:
            book_list.remove(issue_book)
            issued_list.append(issue_book)
    elif choice==3:
        return_book=input("Enter the book name you want to return: ")
        book_list.append(return_book)
    elif choice==4:
        for i in book_list:
            print(i)
    elif choice==5:
        for i in issued_list:
            print(i)
    elif choice==6:
        seach_book=input("Enter book name you want search: ")
        if seach_book in book_list:
            print(f"{seach_book} is avaiable for issue.")
        else:
            print(f"{seach_book} in already issued.")
    elif choice==7:
        print("if returned late — 5 rupees per day after 14 days.")
    elif choice<0 and choice>8:
        print("Enter the correct number as per Menu")
    elif choice==8:
        break
        