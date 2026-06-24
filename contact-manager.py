# ==========================================
# GESTIONNAIRE DE CONTACTS
# ==========================================

contacts = []


def ajouter_contact():
    """Ajoute un nouveau contact."""
    nom = input("Nom : ")
    telephone = input("Téléphone : ")
    email = input("Email : ")

    contact = {
        "nom": nom,
        "telephone": telephone,
        "email": email
    }

    contacts.append(contact)
    print("\n✅ Contact ajouté avec succès.\n")


def afficher_contacts():
    """Affiche tous les contacts."""
    if not contacts:
        print("\n❌ Aucun contact enregistré.\n")
        return

    print("\n===== LISTE DES CONTACTS =====")
    for i, contact in enumerate(contacts, start=1):
        print(f"\nContact {i}")
        print(f"Nom       : {contact['nom']}")
        print(f"Téléphone : {contact['telephone']}")
        print(f"Email     : {contact['email']}")
    print()


def rechercher_contact():
    """Recherche un contact par nom."""
    nom_recherche = input("Entrez le nom à rechercher : ").lower()

    trouve = False

    for contact in contacts:
        if contact["nom"].lower() == nom_recherche:
            print("\n✅ Contact trouvé :")
            print(f"Nom       : {contact['nom']}")
            print(f"Téléphone : {contact['telephone']}")
            print(f"Email     : {contact['email']}\n")
            trouve = True
            break

    if not trouve:
        print("\n❌ Contact introuvable.\n")


def supprimer_contact():
    """Supprime un contact par nom."""
    nom_supprimer = input("Entrez le nom du contact à supprimer : ").lower()

    for contact in contacts:
        if contact["nom"].lower() == nom_supprimer:
            contacts.remove(contact)
            print("\n✅ Contact supprimé avec succès.\n")
            return

    print("\n❌ Contact introuvable.\n")


def menu():
    """Affiche le menu principal."""
    while True:
        print("===== GESTIONNAIRE DE CONTACTS =====")
        print("1. Ajouter un contact")
        print("2. Afficher les contacts")
        print("3. Rechercher un contact")
        print("4. Supprimer un contact")
        print("5. Quitter")

        choix = input("\nVotre choix : ")

        if choix == "1":
            ajouter_contact()
        elif choix == "2":
            afficher_contacts()
        elif choix == "3":
            rechercher_contact()
        elif choix == "4":
            supprimer_contact()
        elif choix == "5":
            print("\n👋 Au revoir !")
            break
        else:
            print("\n❌ Choix invalide.\n")


# Lancement du programme
if __name__ == "__main__":
    menu()
