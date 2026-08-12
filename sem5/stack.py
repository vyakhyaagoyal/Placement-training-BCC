#stack implementation using list or array
import sys #this contains exit function
class Stack:
    #constructor
    def __init__(self, stackSize):
        self.stackSize= stackSize
        self.mystack = [] #stack has initialized
        
    def isFull(self):
        if len(self.mystack)==self.stackSize:
            return True
        else:
            return False

    def isEmpty(self):
        if len(self.mystack)==0: #self.mystack==[] in python
            return True
        else:
            return False

    def push(self, value):
        if self.isFull():
            print("Stack is full")
        else:
            self.mystack.append(value)
            print("Element pushed to the stack", value)

    def pop(self):
        if self.isEmpty():
            print("Stack is empty")
        else:
            print("Element popped from stack", self.mystack.pop())
            #in python, pop belongs to class "list"
            #for java where pop is not present
            #if(len(self.mystack))

    def peek(self):
        if self.isEmpty():
            print("Stack is empty")
        else:
            print("Top element:", self.mystack[len(self.mystack)-1])
            #in python
            #print("Top element:", self.mystack[-1])

    def delete(self):
        #self.mystack.delete
        #del self.mystack
        self.mystack=None #deletes memory as well
        print("Stack deleted")

    def display(self):
        if self.mystack is None:
            print("Stack does not exist")
        elif self.isEmpty():
            print("Stack is empty")
        else:
            print("Stack:", self.mystack) #this will print the stack horizontally


size = int(input("Enter size of stack: "))
obj= Stack(size)

while True:
    print("1. Push operation")
    print("2. pop operation")
    print("3. peek operation")
    print("4. isempty")
    print("5. isfull")
    print("6. delete a stack operation")
    print("7. display operation")
    print("8. exit operation")

    choice=int(input("Enter your choice:"))

    if choice==1:
        value=int(input("Enter value to be pushed in the stack:"))
        obj.push(value)
    elif choice==2:
        obj.pop()
    elif(choice==3):
        obj.peek()
    elif(choice==4):
        print(obj.isEmpty())
    elif(choice==5):
        print(obj.isFull())
    elif(choice==6):
        obj.delete()
    elif(choice==7):
        obj.display()
    else:
        sys.exit()
        #break



