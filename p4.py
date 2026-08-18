max=5
q=[]
def insert (element):
    if len(q)==max:
        print("Queue is full")
    else:
        q.append(element)
        print("Inserted element:",element)

def delete():
    if len(q)==0:
        print("Queue is empty")
    else:
        element=q.pop(0)
        print("Deleted element:",element)   

insert(10)
insert(20)
insert(30)
insert(40)
insert(50)
print("Queue:",q)
insert(60)
delete()
delete()
delete()
print("Queue:",q)
delete()
delete()
delete()
