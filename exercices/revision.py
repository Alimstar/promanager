titre = input("Titre : ").strip() 
if len(titre) < 5: 
    print("Le titre doit contenir au moins 5 caractères.") 
elif "réseau" in titre.casefold(): 
    print("Demande liée au réseau") 
else:
    print("Titre accepté") 