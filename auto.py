import json

faljnev = "szervizadat.json"
#Autolista betölttése
def load_cars():
  try:
    with open(faljnev, "r") as f:
          return json.load(f)
  except FileNotFoundError:
    return[]
#Autolista mentés
def save_cars(cars):
    with open(faljnev, "w") as f:
      json.dump(cars, f, indent=4)
#Lista kiiratása
def lista_cars(cars):
    if not cars:
      print("Nincsen egyetlen autó sem az adatbázisban")
    else:
      print("\nAutók listája")
      for i, car in enumerate(cars,start=1):
          print(f"{i}.{car["marka"]} ; {car["modell"]} ; {car["evjarat"]}")

 #Autó hozzáadása
def add_car(cars):
     marka = input("Márka")
     modell =input("Modell")
     evjarat =input("GYártási év:")
     if marka and modell and evjarat:
       cars.append({"marka": marka, "modell": modell, "evjarat": evjarat})
       save_cars(cars)
       print ("Autó hozzáasdás")
     else: 
      print("Hiba: minden mezőt ki kell tölteni")

#Fő függvény
def main():
  cars = load_cars()
  while True:
    print("\n----Autó app---")
    print("1.Autók listázása")
    print("2.Új ató hozzáadása")
    print("3.Kilépés")
    choice = input ("Válasz egy opciót (1-3): ")
    match choice: 
         case "1":
          lista_cars(cars)
         case "2":
          add_car(cars)
         case "3":
          print("kilépés.....")
          break
         case _:
          print("Érvénytelen választás, próbáld ujra") 

if __name__=="__main__":
   main()
