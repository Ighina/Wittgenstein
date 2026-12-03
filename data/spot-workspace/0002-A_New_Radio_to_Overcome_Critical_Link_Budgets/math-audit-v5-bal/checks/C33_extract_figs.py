import re,base64,sys
paper,out=sys.argv[1],sys.argv[2]
for i,l in enumerate(open(paper,encoding='utf-8'),1):
    m=re.match(r'!\[(Figure \d+)\]\(data:image/jpeg;base64,([^)]*)\)',l)
    if m:
        fn=f"{out}/C33_{m.group(1).replace(' ','')}_l{i}.jpg"
        open(fn,'wb').write(base64.b64decode(m.group(2))); print(fn)
