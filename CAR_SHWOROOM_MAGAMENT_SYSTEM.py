# ---------------- CAR SHOWROOM MANAGEMENT ----------------

cars = {                                                              
    "BMW": [
         {"model": "BMW i7", "price": 25000000, "color": "Black"},          # We store all car details inside a dictionary                                                                
        {"model": "BMW M5", "price": 21000000, "color": "white"},           #Key - Company name (BMW, AUDI, Toyota)
        {"model": "BMW XM", "price": 25500000, "color": "Greay"},           #Value - List of cars
        {"model": "BMW iX", "price": 14000000, "color": "black"}],          #Each car has: Model,Price,Color
    
    "AUDI": [
        {"model": "AUDI A7", "price": 26000000, "color": "Red"},
        {"model": "AUDI RS7 Sportback", "price": 34000000, "color": "Silver"},
        {"model": "AUDI e-tron GT", "price": 1000000, "color": "Black"},
        {"model": "AUDI Q8", "price": 900000, "color": "White"}
        
    ],
    "Toyata": [
         {"model": "Vellfire", "price": 12000000, "color": "Black"},
        {"model": "Fortuner", "price": 5000000, "color": "Black"},
        {"model": "Land Crusire", "price": 215000000, "color": "White"},
        {"model": "Camry", "price": 5000000, "color": "Greay"},
    ]
}

print("===================================")
print("   WELCOME TO CAR SHOWROOM")             #This Show the welcome msg
print("===================================")

input("Press Enter to enter the car showroom...")       #input() pauses the program until the user presses Enter.

# -------- SELECT COMPANY --------
print("\nSelect Any Car Company:")          #Select car any company
com_list = list(cars.keys())                #Converts dictionary keys (company names) into a list.
                                             #Example: ["BMW", "AUDI", "Toyata"]
                                             
for i in range(len(com_list)):              #Shows companies with numbers.
    print(i + 1, ".", com_list[i])

com_name = int(input("Enter Car Company: "))    #User select company
com_name = com_list[com_name-1]                 #Number is converted to actual company name.
                                                #Ex user enter 1 so 1 is actual company no is BMW

# -------- SELECT MODEL LOOP --------
while True:                                            #while true:- loop allow user to go back and reselect model.
    print("\nAvailable Models in", com_name)           #ex chcek model or continue booking
    car_model= cars[com_name]                   #Display all models of selected company.

    for i in range(len(car_model)):
        print(i + 1, car_model[i]["model"],                     #Display models, price and color
              " Price:", car_model[i]["price"],            
              " Color:", car_model[i]["color"])

    model_choice = int(input("Enter The Car Model: "))       # User select model and price stored.
    sel_car = car_model[model_choice -1]                     #Selected car details are stored in sel_car.

    print("\nCar Details")                                      
    print("Company :", com_name)                             # Show selected car details
    print("Model   :", sel_car["model"])
    print("Price   :", sel_car["price"])
    print("Colour  :", sel_car["color"])

    print("\n1. Check-Other Car Models ")                   
    print("2. No Check Continue Car Booking")                            

    back_choice = int(input("Enter your choice: "))       
    
    if back_choice == 1:
        print("Way Not Sir/Madam..!!  Select Car Model")  #If user chooses 1, loop start and again display select compy cars model
    elif back_choice == 2:
        print("No Problem Sir/Madam...!! Continue Car Booking Process.") #if uder choses 2, loop break and booking process start
        break
    else:
        print("Invalid Choice\n")
        exit()

# -------- BOOKING PROCESS --------
print("\n------ CAR BOOKING PROCESS ------")

cus_name = input("Enter Customer Name: ")
cus_mob = input("Enter Mobile Number: ")        #customer details.
cus_add = input("Enter Address: ")

quantity = int(input("Enter Car Quantity: "))

total_amount = sel_car["price"] * quantity      #Calculates total price.

# -------- PAYMENT PROCESS --------
print("\nPayment Process")
print("1. Cash")
print("2. Card")

pay_choice = int(input("Enter payment mode: "))

if pay_choice == 1:                    #if user Enter 1 so condition true and py mode cash
    pay_mode = "Cash"
    
elif pay_choice == 2:                     # if user Enter 2 so  condition true and py mode card
    pay_mode = "Card"
else:
    print("!!--Invalid Choice--!!\n")   #if user enter another no condition false and exit
    exit()
    
print("\nPayment Successfully Done...")

# -------- FINAL BILL --------
print("\n-------------------------------")
print("        THIS IS YOUR BOOKING DETAILS\n")

print("Customer Name :", cus_name)
print("Mobile No     :", cus_mob)
print("Address       :", cus_add)                       #Displays complete bill details.
print("-----------------------------------\n")          #Works like a real showroom invoice
print("Company Name  :", com_name)
print("Model Name    :", sel_car["model"])
print("Choice No     :", model_choice)
print("Colour        :", sel_car["color"])
print("Quantity      :", quantity)
print("Payment Mode  :", pay_mode)
print("TOTAL AMOUNT  :", total_amount)

print("THANK YOU FOR VISITING OUR SHOWROOM")        #End of Program