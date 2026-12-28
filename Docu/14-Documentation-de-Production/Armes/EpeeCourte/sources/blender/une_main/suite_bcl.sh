python3 bcl_gardes.py > b1.log 2>&1
python3 -c "
import json; d=json.load(open('bcl_gardes.json')); d['VD'],d['VH']=d['DROITE'],d['HAUT']; json.dump(d,open('bcl_gardes.json','w'))"
rm -f bcl_coups.json bcl_tard.json bcl_bosses.json
python3 bcl_axes.py > b2.log 2>&1
python3 bcl_coups.py > b3.log 2>&1
python3 bcl_liens.py tard > b4.log 2>&1
python3 bcl_liens.py > b5.log 2>&1
echo fini > suiteb.log
