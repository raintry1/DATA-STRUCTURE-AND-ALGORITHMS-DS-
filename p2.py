max=5
stack=[]
top=-1
print(stack,"stack before all op")
#push op
def push (iteam):
    global top

    if top==max-1:
        print("stack is full!")
    else:
        stack.append(iteam)
        top=top+1

    print("stack after push", stack)

def pop():
    global top
    if top==-1:
        print("stack underflow")
    else:
        stack.pop()
        top-=1
        print("stack after pop",stack)

push(1)
push(2)
print(stack)

pop()
pop()
print("full stack ater all op",stack)

