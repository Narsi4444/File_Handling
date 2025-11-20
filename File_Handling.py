import json
ll=[]   
with open(r'C:\Users\Admin\Desktop\LEARNING\Required _files\example_json.json','r') as file:
    for line in file:
        nl=line.strip()
        if line:
            nl=json.loads(nl)
            ll.append(nl)
            print(nl['integer'])


with open(r'C:\Users\Admin\Desktop\LEARNING\Required _files\example_json.json','w') as wf:
    for i in ll:
        if i['integer']%2==0:
            i["even_odd"]="even"
            wf.write(json.dumps(i)+"\n")
        else:
            i["even_odd"]="odd"
            wf.write(json.dumps(i)+"\n")