"""Stosuje korektę do zdjęć terminalu w źródle prototypu. Kopia oryginałów: foto/oryginaly/. Użycie: python3 apply.py 1|2"""
import sys, os, shutil, glob
sys.path.insert(0, os.path.dirname(__file__))
from grade import grade
from PIL import Image
U = '/home/user/work/silekol/wp-content/uploads/'
NAMES = ['chwytak-uslugi', 'historia-terminal', 'magazyn-towary', 'metanol-wagony', 'mocznik-magazyn', 'nabrzeze-dzwig', 'terminal-lotnicze', 'zbiorniki']
files = [f for n in NAMES for f in glob.glob(f'{U}2026/12/stn/{n}-*.jpg')]
files += glob.glob(U + '2026/11/silekol-design-terminal-panorama*.jpg') + glob.glob(U + '2026/11/silekol-design-terminal-z-lotu-ptaka*.jpg') + glob.glob(U + '2026/11/silekol-design-terminal-silosy*.jpg')
B = '/home/user/work/foto/oryginaly/'
s = int(sys.argv[1])
for f in files:
    b = B + os.path.relpath(f, U)
    if not os.path.exists(b):
        os.makedirs(os.path.dirname(b), exist_ok=True); shutil.copy2(f, b)
    grade(Image.open(b), s).save(f, quality=86, optimize=True, progressive=True)
    print(os.path.relpath(f, U))
