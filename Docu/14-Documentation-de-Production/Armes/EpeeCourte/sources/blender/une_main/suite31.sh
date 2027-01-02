cp bosses.json bosses_avant31.json
python3 pre.py > pre.log 2>&1
python3 trans8.py > trans.log 2>&1
python3 axes10.py > axes10.log 2>&1
python3 rendu10.py > rendu10.log 2>&1
python3 bcl_gardes.py > b1.log 2>&1
python3 -c "
import json; d=json.load(open('bcl_gardes.json')); d['VD'],d['VH']=d['DROITE'],d['HAUT']; json.dump(d,open('bcl_gardes.json','w'))"
rm -f bcl_coups.json bcl_tard.json bcl_bosses.json
python3 bcl_axes.py > b2.log 2>&1
python3 bcl_coups.py > b3.log 2>&1
python3 bcl_liens.py tard > b4.log 2>&1
python3 bcl_liens.py > b5.log 2>&1
python3 bcl_axes10.py > bax.log 2>&1
python3 bcl_rendu10.py > bre.log 2>&1
python3 chocs_tous.py > chocs10.log 2>&1
cp /tmp/tous10.json /tmp/tous10b.json
python3 choc_h.py > choch.log 2>&1
echo fini > suite31.log
