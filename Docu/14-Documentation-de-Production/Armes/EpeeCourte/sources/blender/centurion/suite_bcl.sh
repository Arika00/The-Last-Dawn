python3 -c "
import json; d=json.load(open('/home/claude/ea8/bcl_gardes.json')); json.dump({'VD':d['DROITE'],'VH':d['HAUT']},open('bcl_vieux.json','w'))"
python3 bcl_gardes.py > b1.log 2>&1
python3 -c "
import json; d=json.load(open('bcl_gardes.json')); d.update(json.load(open('bcl_vieux.json'))); json.dump(d,open('bcl_gardes.json','w'))"
python3 bcl_axes.py > b2.log 2>&1
python3 bcl_coups.py DROITE GAUCHE HAUT BASH_DROITE BASH_GAUCHE BASH_HAUT > b3.log 2>&1
python3 bcl_liens.py tard > b4.log 2>&1
python3 bcl_liens.py > b5.log 2>&1
python3 bcl_course.py > b6.log 2>&1
echo fini > suiteb.log
