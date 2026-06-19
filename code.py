while True:
    print("1.Add Expense")
    print("2.View Expense")
    print("3.Search Expense")
    print("4.Delete Expense")
    print("5.Show total")
    print("6.Exit")

    choice = input("Enter the choice:\n")

    # 1. Add Expense
    if choice == "1":
        category = input("Enter the category : \n")
        amount = float(input("Enter the amount: \n"))

        with open("data.txt","a") as f:
            f.write(f"Category : {category}, Amount : {amount}\n")
            
    # 2. View Expenses
    elif choice == "2":
        with open("data.txt","r") as f:
            all_expense = f.read()
            print(all_expense)
    
    # 3. Search Expense
    elif choice == "3":
        category = input("Enter the category : \n")

        found = False

        with open("data.txt","r") as f:
            
            for line in f:
                if category in line:
                    print(line)
                    found = True
            if not found :
                print("category not found")

    # 4. Delete Expense
    elif choice == "4":
        category = input("Enter the category : \n")

        with open("data.txt","r") as f:
            data = f.readlines()

            new_data = []

            for line in data:
                if category not in line:
                    new_data.append(line)
        
        with open("data.txt", "w") as f:
            for line in new_data:
                f.write(line)
        
    # 5. Show Total Expense
    elif choice == "5":

        total = 0

        with open("data.txt", "r") as f:

            for line in f:

                amount = line.split("Amount : ")[1]

                total += float(amount)

        print("Total Expense =", total)
        
    # 6. Exit
    elif choice == "6":
        break