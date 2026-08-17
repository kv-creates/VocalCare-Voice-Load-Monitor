import csv
def run(root):
 sessions=[('rehearsal-1',72,86,3),('rehearsal-2',48,70,1),('show-1',91,94,4),('podcast',34,62,1)];rows=[]
 for name,minutes,effort,breaks in sessions:r=round(minutes*effort/100/(breaks+1),2);rows.append({'session':name,'minutes':minutes,'effort':effort,'breaks':breaks,'load_index':r,'advice':'RECOVERY' if r>35 else 'MONITOR'})
 p=root/'artifacts/voice_load_report.csv';p.parent.mkdir(exist_ok=True)
 with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 return p
