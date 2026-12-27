python3 bras7.py 80000 8 DROITE > a1.log 2>&1
python3 trans8.py 2 > a2.log 2>&1
python3 chocs8.py opt > a3.log 2>&1
python3 bcl_coups.py DROITE GAUCHE HAUT > a5.log 2>&1
python3 bcl_liens.py tard > a6.log 2>&1
python3 bcl_liens.py > a7.log 2>&1
echo fini > a8.log
