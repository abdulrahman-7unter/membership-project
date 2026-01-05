admins = ["Ahmed", "Osama",  "Sameh", "Manal", "Rahma","Mahmoud", "Enas"]

name = input("Please Type Your Name ").strip().capitalize()

if name in admins :
    print(f"Hello {name} Welcome back")


    option = input("Delete or Update Your Name ?").strip().capitalize()

    if option == "Update" or option == "U":
        theNewName = input("Your New Name Please ").strip().capitalize()
        admins [admins.index(name)]=theNewName
        print("Name Updeted. ")
        print(admins)


    if option == "Delete" or option == "D":
         admins.remove(name)
         print( "Name Deleted ")
         print(admins)

    else :
        print("wrong option Choosed")


else :
    status = input("Not Admin, Add You Y,N ? ").strip().capitalize()

    if status == "Yes" or status =="Y":
        print("You Have Been Added ")

        admins.append(name)


    else:
        print("You Are Not Added.")

        

        


   