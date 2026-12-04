
import sys
import os
import ast
from pathlib import Path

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

def ast_files(chemin, relatif):
    list_functions = []
    with open(chemin, encoding="utf-8") as f:
        text = f.read()
    lignes = text.splitlines(keepends=True)
    tree = ast.parse(text)
    for root in ast.walk(tree):
        if isinstance(root, (ast.ClassDef, ast.AsyncFunctionDef, ast.FunctionDef)):
            # print(f"{root.name} {root.lineno} {root.end_lineno}")
            debut = root.lineno
            if root.decorator_list:
                debut = root.decorator_list[0].lineno
            if isinstance(root, ast.ClassDef):
                fin = root.end_lineno
                for element in root.body:
                    if isinstance(element, (ast.FunctionDef, ast.AsyncFunctionDef)):
                        fin = element.lineno - 1
                        if element.decorator_list:
                            fin = element.decorator_list[0].lineno - 1
                        break
                code = "".join(lignes[debut - 1: fin])
                list_functions.append({"name": root.name,"file": relatif,"type": type(root).__name__, "begin": debut, "end": fin, "code": code})
                continue
            code = "".join(lignes[debut - 1: root.end_lineno])
            list_functions.append({"name": root.name,"file": relatif,"type": type(root).__name__, "begin": debut, "end": root.end_lineno, "code": code})

    return list_functions


def whole_file(complet, relatif, fichiers):
    dic = []
    with open(complet, "r", encoding="utf-8", errors="replace") as f:
        contenu = f.read()
    nb_lignes = len(contenu.splitlines())
    dic.append({"name": fichiers.name, "file": relatif, "type": "file", "begin": 1, "end": nb_lignes, "code": contenu})
    return dic


chunks = []

if len (sys.argv) == 1:
    print ("Usage: index.py <directory>")
    sys.exit(1)
for complet, relatif in list_files(sys.argv[1]):
    fichiers = Path(complet)
    if fichiers.suffix.lower() == ".py":
        try:
            fiches = ast_files(complet, relatif)
        except (SyntaxError, UnicodeDecodeError):
            print(f"Unable to analyze {relatif}")
            chunks.extend(whole_file(complet, relatif, fichiers))
            continue
        chunks.extend(fiches)
    else:
        chunks.extend(whole_file(complet, relatif, fichiers))

print(len(chunks))



