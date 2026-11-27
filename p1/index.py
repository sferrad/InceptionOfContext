
import sys
import os
import ast

def list_files(racine):
    files = []
    exclu = set(["node_modules", ".git", "dist", "build", "venv", ".venv", "__pycache__"])

    if os.path.isdir(racine):
        for dossier, sous_dossiers, fichiers in os.walk(racine):
            a_garder = []
            for d in sous_dossiers:
                if d in exclu:
                    continue
                if d.startswith("."):
                    continue 
                a_garder.append(d)
            sous_dossiers[:] = a_garder

            for fichier in fichiers:
                if fichier.startswith("."):
                    continue
                chemin_complet = os.path.join(dossier, fichier)
                if os.path.islink(chemin_complet):
                    continue
                if os.path.getsize(chemin_complet) > 1_000_000:
                    continue
                with open(chemin_complet, "rb") as f:
                    debut = f.read(1024)
                if b"\x00" in debut:
                    continue
                chemin_relatif = os.path.relpath(chemin_complet, racine)
                files.append((chemin_complet, chemin_relatif))
    else:
        print("Please use a valid directory")
        sys.exit(1)
    return (files)

def ast_files(chemin):
    with open(chemin, encoding="utf-8") as f:
        text = f.read()
    tree = ast.parse(text)
    for root in ast.walk(tree):
        if isinstance(root, (ast.ClassDef, ast.AsyncFunctionDef, ast.FunctionDef)):
            print(f"{root.name} {root.lineno} {root.end_lineno}")
    

if len (sys.argv) == 1:
    print ("Usage: index.py <directory>")
    sys.exit(1)
for complet, relatif in list_files(sys.argv[1]):
    print(relatif)

ast_files("demo/garage/service.py")

