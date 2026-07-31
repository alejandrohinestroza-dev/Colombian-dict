colombian_dict = {
    "bacano": "Algo que nos parezca muy bueno o especial",
    "nea": "Alguien que parece una persona mala",
    "cascar": "Pegarle a alguien",
    "ez": "Significa algo que nos parecio muy facil",
    "camellar": "Trabajar",
    "ntp": "No te preocupes",
    "preñada": "Mujer embarazada",
    "parcero": "Amigo o Compa",
    "berraco": "Alguien muy arriesgado o valiente",
    "parchado": "Alguien Relajado",
    "Amañado": "Alguien que le gusto mucho tal lugar"
}

word = input("Escribe una palabra que no entiendas")

if word in colombian_dict.keys():
    print("El significado de tu palabra es:",colombian_dict[word])
else:
    print("No encuentro tu palabra")
