print("DEBUT DU FICHIER")
def total(ventes):
    somme = 0
    for x in ventes:
        somme = somme + x
    return somme
print(total([1500, 2000, 750]))   # 4250

print("==================================================================")
def plus_grosse(ventes):
    if len(ventes) == 0:
        return None
    plus_grand = ventes[0]
    for x in ventes:
        if x > plus_grand:
            plus_grand = x
    return plus_grand

print(plus_grosse([1500, 2000, 750]))   # 2000

print("==================================================================")
def positions_grosses(ventes, seuil):
    plus = []
    for i in range(len(ventes)):
        if ventes[i] > seuil:
            plus.append(i)
    return plus
print(positions_grosses([1500, 2000, 750, 3000], 1800))   # [1, 3]

print("==================================================================")

prix = {"biere": 1000, "soda": 500, "eau": 300}
def prix_boisson(prix, boisson):
   
    if boisson in prix:
        return prix[boisson]
    else:
        return "inconnue"

print(prix_boisson(prix, "soda"))     # 500
print(prix_boisson(prix, "whisky"))   # inconnue

print("==!!!!!================================================================")

def montant_commande(prix, commande):
    somme = 0
    for boisson in commande:
        if boisson in prix:
            somme += prix[boisson]
        if boisson not in prix:
            print(f"Attention : le prix de {boisson} n'est pas inclus")
    return somme
print(montant_commande(prix, ["biere", "biere", "soda"]))   # 2500
print(montant_commande(prix, ["biere", "biere", "soda"]))   # 2500
print(montant_commande(prix, ["biere", "whisky"]))          # dépend de ton choix
print(montant_commande(prix, []))                           # 0

print("==================================================================")

def compter(commande):
    nombre = {}
    for boisson in commande:
        nombre[boisson] = 0
    for boisson in commande:
        if boisson in nombre:
            nombre[boisson] = nombre[boisson] + 1
    return nombre
print(compter(["biere", "soda", "biere", "eau", "biere"]))
# {'biere': 3, 'soda': 1, 'eau': 1}
print("==================================================================")

def clients_uniques(passages):
    diff = set()
    nombre = 0
    for client in passages:
        if client not in diff:
            diff.add(client)
    return len(diff)
print(clients_uniques(["Ali", "Fatime", "Ali", "Moussa", "Fatime"]))   # 3

