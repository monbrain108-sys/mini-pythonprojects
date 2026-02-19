option_list = ["1- fried rice and chicken",
                "2- fried plantains and stew",
                "3- plantains and ndole",
                "4- achu", 
                "5- water fufu and eru",
                "6- garri and okra",
                "7- salad",
                "8- yams and cabbage",
                "9- fries",
                "10- fufu and vegetables"
]


def view_option():
     print("*"  *10 + "MENU LIST" + "*"  *10 )
     
     for option in option_list:
      print(option)
def please_make_an_order():
    for choice in option_list:
        print(int((input("MAKE CHOICE: "))))
        if choice in option_list:
            print("Be ready in 5minutes") 
        else:
            print("invalid choice please enter a valid choice") 
while True:
    print("*SELECT OPTION*")
    print("1-view option")
    print("2-please make an order")
    print("3-EXIT")
    
    try:
      choice = int(input("\nEnter choice: "))
    except ValueError:
        print("Enter a valid number")
        continue
    if choice == 1:
        view_option()
    elif choice == 2:
        please_make_an_order()
    elif choice == 3:
        print("Exit...")
        break
else:
    print("invalid choice, try again")
        
