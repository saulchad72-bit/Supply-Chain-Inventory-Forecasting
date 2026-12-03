import csv,json,math
from collections import defaultdict
from pathlib import Path

def run(source,destination):
    bysku=defaultdict(lambda:{'units':0,'days':set(),'stock':0,'lead_days':0})
    for r in csv.DictReader(open(source,newline='')):
        x=bysku[r['sku']];x['units']+=int(r['units_sold']);x['days'].add(r['date']);x['stock']=int(r['on_hand']);x['lead_days']=int(r['lead_days'])
    output=[]
    for sku,x in sorted(bysku.items()):
        avg=x['units']/len(x['days']);target=math.ceil(avg*x['lead_days']*1.2)
        output.append({'sku':sku,'avg_daily_demand':round(avg,2),'reorder_point':target,'on_hand':x['stock'],'reorder':x['stock']<target})
    result={'items':output};Path(destination).write_text(json.dumps(result,indent=2));return result
