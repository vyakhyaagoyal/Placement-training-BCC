# Online Python compiler (interpreter) to run Python online.
# Write Python 3 code in this online editor and run it.
class Tree:
    def __init__(self, data):
        self.data = data  #['Drinks'] ['Hot'] ['Cold']
        self.child=[]

    def addChild(self, node): #['Drinks', 'Hot', 'Cold', 'Tea', 'Coffee',   ]
        self.child.append(node)

#we dont have to call it, if print use kiya toh ye explicity call hoga 
    def __str__(self, level=0):
        ret=" "* level + str(self.data)+ "\n"
        for ch in self.child:
            ret +=ch.__str__(level+1)
        return ret 


rootNode = Tree("Drinks ")
hot      = Tree("Hot")       
cold     = Tree("Cold")  

rootNode.addChild(hot)
rootNode.addChild(cold)

tea= Tree("Tea")
coffee= Tree("Coffee")

hot.addChild(tea)
hot.addChild(coffee)
#orderwise append hoga 

alcoholic= Tree("Alcoholic")
nonalcoholic= Tree("Non alcoholic")

cold.addChild(alcoholic)
cold.addChild(nonalcoholic)

print(rootNode)