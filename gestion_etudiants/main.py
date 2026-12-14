
print("=== GESTION DES ETUDIANTS ===")

matricule = input("Entrer le matricule :")

nom = input("Entrer le nom :")

prenom = input("Entrer le prenom :")

age = int(input("Entrer l'age :"))

filiere = input("Entrer la filiere :")

# Liste des matricules déjà enregistrés
matricules = [ "ET003"]

# Vérification de l'âge
if age >= 16:
    print("Age valide")
else:
    print("Age invalide : l'etudiant doit avoir au moins 16 ans")

# Vérification de l'existence du matricule
if matricule in matricules:
    print("Erreur : ce matricule existe deja")
else:
    print("Matricule disponible")
