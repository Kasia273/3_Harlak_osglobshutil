import os, glob, shutil, sys
print("""
    UWAGA
    1. Ścieżki do folderów należy podawać w odpowiednim formacie:
    - Windows PowerShell: np.: C:/Users/kasia/OneDrive/Pulpit/pliki_fasta;
    - WSL: np.: /mnt/c/Users/kasia/OneDrive/Pulpit/pliki_fasta;
    - Linus: zawsze używaj slasha "/" w ścieżkach.
    2. Podana ścieżka musi reprezentować folder. Jeśli skrypt zglasza "Podana ścieżka nie reprezentuje folderu!", sprawdź czy nie reprezentuje ona pliku.
    2. Unikaj kopiowania ścieżek w celu uniknęciu dodawania niewidocznych znaków Unicode - ścieżkę najlepiej wpisać ręcznie.
    3. Folder docelowy zostanie utworzony automatycznie - nie musisz sam go tworzyć.
    4. Jeśli skrypt zglasza "Podany folder nie istnieje!", sprawdź czy dobrze wpisales ścieżkę do folderu, w którym znajdują się pliki fasta.
    5. Pliki fasta muszą mieć rozszerzenie: ".fa", ".FA", ".fasta" lub ".FASTA".
""")
folder_zrodlowy = input("Proszę podać ścieżkę do folderu z plikami FASTA: ").strip()
folder_docelowy = "analiza_sekwencji"
if not os.path.exists(folder_zrodlowy):
    print("Podany folder nie istnieje!")
    sys.exit(1)
if not os.path.isdir(folder_zrodlowy):
    print("Podana ścieżka nie reprezntuje folderu!")
    sys.exit(1)
if not os.path.exists(folder_docelowy):
    os.makedirs(folder_docelowy)
fasta_extensions = ["*.fasta", "*.FASTA", "*.fa", "*.FA"]
pliki_fasta = []
for ext in fasta_extensions:
    pliki_fasta.extend(glob.glob(os.path.join(folder_zrodlowy, ext)))
pliki_fasta = list(set(pliki_fasta))
print(f"Znaleziono {len(pliki_fasta)} plików fasta.")
def zaladuj_sekwencje(sciezka):
    with open(sciezka, "r") as f:
        lines = f.readlines()
    sekwencja = "".join(line.strip() for line in lines if not line.startswith(">"))
    return sekwencja.upper()
for sciezka in pliki_fasta:
    nazwa_pliku = os.path.basename(sciezka)
    sciezka_docelowa = os.path.join(folder_docelowy, nazwa_pliku)
    try:
        shutil.copy2(sciezka, sciezka_docelowa)
    except Exception as e:
        print(f"Błąd kopiowania {nazwa_pliku}: {e}")
        continue
    sekwencja = zaladuj_sekwencje(sciezka)
    A, T, G, C = sekwencja.count("A"), sekwencja.count("T"), sekwencja.count("G"), sekwencja.count("C")
    GC = (G + C) / len(sekwencja) * 100 if len(sekwencja) > 0 else 0
    print(f"""
Plik: {nazwa_pliku};
Długość sekwencji: {len(sekwencja)} pz;
Ilość nukleotydów: A = {A}, T = {T}, G = {G}, C = {C};
Zawartość GC: {round(GC, 2)}%.
""")
    wynik = os.path.join(folder_docelowy, nazwa_pliku + "_analiza.txt")
    with open(wynik, "w") as out:
        out.write(f"""Plik: {nazwa_pliku}
Długość sekwencji: {len(sekwencja)} pz
Adenina (A): {A}
Tymina  (T): {T}
Guanina (G): {G}
Cytozyna (C): {C}
Zawartość GC: {round(GC, 2)}%
""")
print("Gotowe! Pliki FASTA oraz analizy zostały zapisane do folderu 'analiza_sekwencji'.")