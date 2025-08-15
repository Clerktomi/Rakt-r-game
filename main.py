raktarak_neve = ["Angel Pine","West Wood","San Diego","South Maria","Central nite"]
raktarak_ara = [150,210,275,350,500]
user = ""
def regisztracio():
    print("Üdv a Tom' Trade Empire-ben 🔥")
    print()
    name = input("Kérem adja meg a játékos nevét: ")
    with open("user.txt","a", encoding="utf-8") as file_write:
        print(f"{name}",file=file_write)
    print()

with open("user.txt","r",encoding="utf-8") as file_read:
    for sor in file_read:
        user = sor.strip()
if len(user) == 0:
    regisztracio()

def game():
    money = 0
    raktarak = []
    inventory = []
    print(f"Üdv újra a Tom' Trade Empire-ben {user} 🔥")
    print()
    print("=== Kereskedelmi Szimulátor ===")
    print()
    print("1. Árucikk vásárlása")
    print("2. Árucikk eladása")
    print("3. Új raktár vásárlása")
    print("5. Státusz")
    print("6. Kilépés")
    print()
    print()
    print()
game()