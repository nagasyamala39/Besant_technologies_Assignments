#DAY-13 list Assignment
#ASSIGNMENT-1
#WAp to remove the value present  at index 4th and add that removed value at 2nd position and end of the list
#l=["ravi",45,"pavan",89,34,"jai","harish","Girl"]
'''l=["ravi",45,"pavan",89,34,"jai","harish","Girl"]
print("orginal:\n",l)
print(l.pop(4))
print("After removing 4th position:\n",l)
l.insert(2,34)
l.append(34)
print("adding 2nd and last place the removing value:\n",l)'''

#ASSIGNMENT-2
#WAP to create a list by picking
#even indexed items from the first list and odd indexed from second list
#l1=[13,4,8,11,9,21,15]
#l2=[8,12,29,4,17]

l1=[13,4,8,11,9,21,15]
l2=[8,12,29,4,3,17]
nl=l1[0::2]+l2[1::2]
print(nl)
