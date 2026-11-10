import sys
import os
import re

def count_bookmarks(file_path):
    if not os.path.isfile(file_path):
        print(f"Erreur : Le fichier '{file_path}' est introuvable.")
        sys.exit(1)

    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    # Détection des balises de liens de favoris (<A HREF="...">)
    bookmarks = re.findall(r'<a\s+[^>]*href=', content, re.IGNORECASE)
    folders = re.findall(r'<h3[^>]*>', content, re.IGNORECASE)

    print(f"Fichier            : {os.path.basename(file_path)}")
    print(f"Nombre de favoris  : {len(bookmarks)}")
    print(f"Nombre de dossiers : {len(folders)}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        target = sys.argv[1]
    else:
        # Si aucun argument n'est fourni, cherche le premier fichier .html du dossier
        html_files = [f for f in os.listdir(".") if f.endswith(".html")]
        if html_files:
            target = html_files[0]
            print(f"Aucun paramètre fourni. Utilisation de : {target}\n")
        else:
            print("Usage : python count_favs.py <fichier_favoris.html>")
            sys.exit(1)

    count_bookmarks(target)
