#enrollment

#This function checks that the username is not duplicated 
# and return True if the file does not exist (no one has registered yet)

def Username_control(user_name):
    try:
        with open("information_user.txt", "r") as file:
            for line in file:

                if f"'user name': '{user_name}'" in line :
                    return False
                
                
        return True
    
    except FileNotFoundError:
        return True


inf_dict= {}

with open ("information_user.txt" , "a") as inf_file:

    while True:

        name= input("Pleas enter your name and last name. when finished pleas enter end : ")
        if name == "end":
           break
        
        while True:     #Checks that the username is unique
         
         user_name = input("Pleas enter your user name : ")
         if Username_control(user_name):
            break 
           
         else:
            print("Username already exists")


        password= input("Pleas enter your password : ")
        
        
        inf_dict={
            "name & lastname": name ,
            "user name" : user_name ,
            "password" : password 
            }
        
        
        inf_file.write(str(inf_dict) + "\n")



#login
with open("information_user.txt" , "r") as login_file:
    
    while True:
        your_user_name= input("welcome to my hotel! enter your user name. when finished pleas enter end : ")
        if your_user_name =="end":
            break

        your_password=input("enter your password pleas : ")

        read_file = login_file.read()
        datas = read_file.split("}")

        login_status = False

        for data in datas :
            if f"'user name': '{your_user_name}'" in data and f"'password': '{your_password}'" in data:
                  login_status = True
                  break

        if login_status == True:
            print("Successful login")
            
        else:
                print("Error! password or user name is incorrect " )

        login_file.seek(0)




#room information

rooms =[
    {"number room" : 1 , "type" : "single room"   , "price" :10 , "amenities" :["TV" , "refrigerator", "Internet"] , "capacity" :1 } ,
    {"number room" : 2 , "type" : "double room"   , "price" :20 , "amenities" :["TV" , "refrigerator", "Internet"] , "capacity" :2 } , 
    {"number room" : 3 , "type" :   "suite"       , "price" :40 , "amenities" :["TV" , "refrigerator", "Internet"] , "capacity" :4 }  ,
    {"number room" : 4 , "type" : "single room"   , "price" :15 , "amenities" :["TV" , "refrigerator"] , "capacity" :1 } , 
    {"number room" : 5 , "type" : "double room"   , "price" :25 , "amenities" :["TV" , "refrigerator"] , "capacity" :2 }  , 
    {"number room" : 6 , "type" :   "suite"       , "price" :60 , "amenities" :["TV" , "refrigerator", "Internet"] , "capacity" :8 } , 
                    ] 
#Prices are in dollars   #price_per_night   


#filter of room
with open ("inf_room.txt" , "w") as room_file:
    
    for room in rooms:
        room_file.write(str(room) + "\n")

with open ("inf_room.txt" , "r") as room_file :  
    
    inf_room = room_file.readlines()
    room_file.seek(0)  

    for line in room_file:
        print(line)


    type_input = input("Enter type of room ( single room or double room or suite) : ").lower()
    type_found = False

    type_filter = []

    for type_room in rooms :
        if type_input == type_room["type"] :
           print(f"room {type_room["number room"]} , {type_room["type"]} , ${type_room["price"]}")

           type_filter.append(type_room)
           type_found = True
    
    if type_found == False:
       print("We don't have a room of this type ")
    

    min_price = int(input("Pleas enter your min price : "))
    max_price = int(input("Pleas enter your max price : "))

    price_filter = []
    price_found = False

    for room in type_filter :
      
      if min_price <= room["price"] <= max_price:

        print( f"Room {room["number room"]} ,  {room["type"]} , ${room["price"]}" )

        price_filter.append(room)
        price_found = True

   
    if price_found == False:
        print("Sorry! We don't have any room in this price range")

   
    amenities_input = []
    amenities_found = False

    while True:
      favorit_amenity = input("Enter amenity (internet / TV / refrigerator) or no matter: ").lower()

      if favorit_amenity == "no matter":
         break

      amenities_input.append(favorit_amenity)

    amenities_filter = []

    #Check each room that passed price filter
    for result in price_filter:
      available = True 
        
      room_amenities = []

      for item in result["amenities"]:
         room_amenities.append(item.lower())

      
      # Check if room contains all requested amenities
      for amenity in amenities_input:
            
            if amenity not in room_amenities:
                  available = False
                  break

      if available ==  True:
            amenities_filter.append(result)
            amenities_found = True

    if amenities_found :
      for result in amenities_filter:
        print(f"Room {result['number room']} , {result['type']} , ${result['price']}")

    else:
         print("Sorry, we cannot provide you with any services ")



from datetime import datetime


user_check_in = datetime.strptime(input("Enter check-in date (YYYY-MM-DD): ") ,"%Y-%m-%d").date()

user_check_out = datetime.strptime(input("Enter check-out date (YYYY-MM-DD): ") , "%Y-%m-%d").date()

reservation_list = []
class Date_reserve:
  
  def __init__(self, room_number, check_in, check_out, status):

    self.room_number = room_number
    self.check_in = check_in      
    self.check_out = check_out    
    self.status = status          

  def check_date(self , user_check_in , user_check_out):
      
      if (self.check_out <= user_check_in or user_check_out <= self.check_in) :
       return True   #you can reserve room
      
      else:
       return False  #this room is reserved
      
  def __str__(self):
   return f"room number {self.room_number}was reserved on the {user_check_in} to {user_check_out} "
         
r1 = Date_reserve( 2 ,
    datetime.strptime("2026-11-22", "%Y-%m-%d").date(),
    datetime.strptime("2026-11-25", "%Y-%m-%d").date() ,
      "active")

reservation_list.append(r1)



final_available_rooms = []

for room in amenities_filter:
    room_available = True

    for r_room in reservation_list:

        if r_room.room_number == room["number room"]:

            if r_room.check_date(user_check_in, user_check_out) == False :
                room_available = False
                break

    if room_available:
        final_available_rooms.append(room)

if final_available_rooms:
    for room in final_available_rooms:
        print(f"Room {room['number room']} , {room['type']} , ${room['price']}")
else:
    print("No room available for this date range")



# print("Available rooms:")
# for room in final_available_rooms:
#     print(f"Room {room['number room']} - Price: {room['price']}")

selected_number = int(input("Enter the room number you want to reserve: "))

selected_room = None

for room in final_available_rooms:
    if room["number room"] == selected_number:
        selected_room = room
        break

if selected_room is None:
    print("Invalid room number ")
    exit()
    

new_reservation = Date_reserve(

        selected_room["number room"],  # room_number
        user_check_in,                 # check_in
        user_check_out,                # check_out
        "active"                       # status
    )

reservation_list.append(new_reservation)



from datetime import datetime

user_room = selected_room["number room"]
invoice = None 



for room in final_available_rooms:

    if room["number room"] == user_room: 
       
       duration = (user_check_out - user_check_in).days
       invoice = duration * int(room["price"])

       print("Total cost:", "$" ,invoice)

if invoice is None:    
    print("Room not found ")
    exit() 



name = input("Enter your name : ")
guests = int (input("Enter guests : "))
statuse = input("Enter your statuse ( active , completed , canceled): ")

reservation_inf = []

reservation_inf.append(
   {
    "name" : name ,
    "number room" : user_room ,
    "user_check_in" : user_check_in , 
    "user_check_out" : user_check_out ,
    "capacity" :guests ,
    "invoice" :invoice ,
    "statuse" :statuse
       }
)

with open("information.txt" , "+a") as r_file:
   r_file . write(str(reservation_inf) + "\n")
   


financial_credit = 100 #$

if financial_credit >= invoice:
   
   financial_credit -= invoice
   print("Reservation successful")
   print(f"Remaining credit: ${financial_credit}")

else:
    print("Your financial credit is not enough ")



class Reservation:
    def __init__(self, name , room_number, check_in, check_out, guests, invoice, status):
        self.name = name
        self.room_number = room_number
        self.check_in = check_in
        self.check_out = check_out
        self.guests = guests
        self.invoice = invoice
        self.status = status

    def show_info(self):
       for r in reservation_inf :
         print(self.name, self.room_number, self.status)    

    def show_active(self):
        for r in reservation_inf :
            if r["statuse"] == "active":
                print(f"Room {r['number room']} , Status: {r['statuse']}")


from datetime import datetime

class Cancel_Reservation(Reservation):

    def __init__(self, name, room_number, check_in, check_out, guests, invoice, status, today):
        super().__init__(name, room_number, check_in, check_out, guests, invoice, status)
        self.today = today


    def cancel(self):

        duration = (self.check_in - self.today).days


        if duration > 2 :
           refund = self.invoice

        else:
           refund = (float(self.invoice)) * 0.5     
        
        for r in reservation_inf:

            if r["number room"] == self.room_number :
                r["statuse"] = "canceled"

        return refund



class CompletedReservation(Reservation):

    def update_status(self, today):
        if today > self.check_out:
            self.status = "completed"

    def show_info(self):
        print(self.name, self.room_number, "completed")




def increase_credit(financial_credit, amount):
    if amount > 0:

        financial_credit += amount
        print(f"Credit increased successfully. New credit: ${financial_credit}")

    else:

        print(" The amount  must be positive")

    return financial_credit


add_amount = int(input("Enter amount to increase credit: "))

financial_credit = increase_credit(financial_credit, add_amount)

with open("information.txt", "a") as r_file:

    r_file.write(str(reservation_inf) + "\n")

    r_file.write(f"Remaining credit: {financial_credit}\n")









