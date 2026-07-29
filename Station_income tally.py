class Station:
      def __init__(self,petrol,diesel,kerosene):
            self.petrol=petrol
            self.diesel=diesel
            self.kerosene=kerosene

      def show_info(self):
          print('petrol',self.petrol)
          print('diesel',self.diesel)
          print('kerosene',self.kerosene)
class Price:
       def __init__(self,petrol_price,diesel_price,kerosene_price):
            self.petrol_price=petrol_price
            self.diesel_price=diesel_price
            self.kerosene_price=kerosene_price

       def show_info(self):
          print('petrol_price',self.petrol_price)
          print('diesel_price',self.diesel_price)
          print('kerosene_price',self.kerosene_price)
class Personels:
    def __init__(self, customers, average_litres):
        self.customers = customers
        self.average_litres = average_litres
        self.tax = 0
        self.shareholders = 0

    def show_info(self):
        print("Customers:", self.customers)
        print("Average litres:", self.average_litres)
        print("Tax:", self.tax)
        print("Shareholders:", self.shareholders)

def calculate_income(station, personel, price):

    petrol_income = (
        personel.customers
        * personel.average_litres
        * price.petrol_price
    )

    diesel_income = (
        personel.customers
        * personel.average_litres
        * price.diesel_price
    )

    kerosene_income = (
        personel.customers
        * personel.average_litres
        * price.kerosene_price
    )

    gross_income = (
        petrol_income
        + diesel_income
        + kerosene_income
    )

    personel.tax = (
        0.05 * petrol_income
        + 0.04 * diesel_income
        + 0.02 * kerosene_income
    )

    personel.shareholders = 0.10 * gross_income

    total_income = gross_income - (
        personel.tax + personel.shareholders
    )

    return total_income

income_list = []
station = None
price = None
personel = None
while True:
      print("\n1. Add station details")
      print("2.Add price details")
      print("3.Add personel details")
      print("4.Tally")
      print("5.Exit")

      choice = input("Enter choice:")

      if choice == '1':
         petrol=float(input("Enter petrol litres available:"))
         kerosene=float(input("Enter kerosene litres available:"))
         diesel=float(input("Enter diesel litres available:"))
         station = Station(petrol, diesel, kerosene)
      elif choice == '2':
           petrol_price= float(input("Enter petrol price per litre:"))
           kerosene_price=float(input("Enter kerosene price per litre:"))
           diesel_price=float(input("Enter diesel price per litre:"))
           price = Price(
    petrol_price,
    diesel_price,
    kerosene_price
)
      elif choice == '3':
           customers= int(input("Enter number of customers:"))
           average_litres = float(
            input("Average litres bought per customer: ")
        )
           personel = Personels(customers,average_litres)
           income_list.append((station, price, personel))
      elif choice =='4':
           if not income_list:
                print("No available details")
           else:
                 for station, price, personel in income_list:
                        print("\n------ Tally ------")
                        station.show_info()
                        personel.show_info()
                        price.show_info()
                                
                        total_income = calculate_income(station, personel,price)
                        print("total_income:", total_income)

      elif choice == '5':
            print("Next time!")
            break
          
      else:
           print("Invalid choice. Please try again.")    