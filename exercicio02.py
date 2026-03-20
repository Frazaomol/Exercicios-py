import os 
os.system("cls")

idade= int(input("Qual a sua idade?  "))

if (idade>=18):
    print(f"Você tem {idade}. Maior de idade")

else:
    print(f"Você tem {idade}. Menor de idade")