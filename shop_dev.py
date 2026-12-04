def open_shop():
    print("Welcome to the shop")
    print("1: Sword: 10 gold")
    print("2: Apple: 5 gold")
    print("3: Torch: 6 gold")
    
    sword = False
    torch = False
    choice = 0

    choice = input("What do you want to buy? ")

    if(choice == "1"):
        print("You bought a sword")
        sword = True
    elif(choice == "2"):
        print("You bought an apple")
    elif(choice == "3"):
        print("You bought a torch")
        torch = True
    else:
        choice = 0
        choice = input("What else do you want to buy? ")    
        if(choice == "1"):
            print("You bought a sword")
            sword = True
        elif(choice == "2"):
            print("You bought an apple")
        elif(choice == "3"):
            print("You bought a torch")
            torch = True
        else:
            print("OK, good luck.")

        # Tee lisäominaisuus, että miekan osto tallentuu muuttujaan
        ## Tee ominaisuus, että voi ostaa soihdun

#print('{sword}')
#print('{torch}')
