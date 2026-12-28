python3 pre.py > pre.log 2>&1
python3 trans8.py > trans.log 2>&1
python3 liens_g.py > liens.log 2>&1
bash suite_bcl.sh
python3 chocs_tous.py > chocs10.log 2>&1
cp /tmp/tous10.json /tmp/tous10b.json
python3 choc_h.py > choch.log 2>&1
echo TOUT > suite2.log
