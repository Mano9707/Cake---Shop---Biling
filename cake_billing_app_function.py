def show_menu():#for showing menus to customers
       print("\t\tWelcome to Mano's Pizza Hut")
       print("1 . Veg Pizza\t\t-100")
       print("2 . Non-Veg Pizza\t\t-130")
       print("3 . Mushroom Pizza\t-140")
       print("4 . Cheese Pizza\t\t-145")
       print("5 . Corn Pizza\t\t-150")
       print("6 . Mixed Pizza\t\t-180")
       print("7 . Peppy Panner Pizza\t-160")
       print()
def get_price(pizza_name):#for getting pizza prices
       if(pizza_name=="Veg Pizza"):
              return 100
       elif(pizza_name=="Non-Veg Pizza"):
              return 130
       elif(pizza_name=="Mushroom Pizza"):
              return 140
       elif(pizza_name=="Cheese Pizza"):
              return 145
       elif(pizza_name=="Corn Pizza"):
              return 150
       elif(pizza_name=="Mixed Pizza"):
              return 160
       elif(pizza_name=="Peppy Panner Pizza"):
              return 180
       else:
              return 0
def take_order():#taking order from customer
       bill=[]
       while True:
              item=input("enter a pizza name or if you ordered enter done:")
              if item=="done":
                     break
              qty=int(input("enter a number of quantity:"))
              price=get_price(item)
              if price==0:
                     print("pizza not found.please choose from the menu")
              else:
                     total=price*qty
                     bill.append((item,qty,price,total))
       return bill
def print_bill(bill):#printing a bill with single item and total item amount
       print("-------Your Pizza Bill-------")
       grand_total=0
       for item,qty,price,total in bill:
              print(item+" X "+str(qty)+" = "+str(total))
              grand_total=grand_total+total
       print("-----------------------------------------")
       print("Total amount:",grand_total)
       print("\t\t\tEnjoy your pizza!")
def main():#Calling function all the functions
       show_menu()
       orders=take_order()
       print_bill(orders)
main()#calling

       
