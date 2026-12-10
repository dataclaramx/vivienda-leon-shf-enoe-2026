import csv,sys
for r in csv.reader(open(sys.argv[1],encoding='latin1')):
    if r[0]=='2026' and r[1]=='1' and r[4]=='León' and r[2]=='' and r[3]=='': print('Python 1T-2026 León todas: Q50',r[7],'avalúos',r[9])
