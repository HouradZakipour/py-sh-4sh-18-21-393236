




list1 = []
list2 = []
list3 = []
list4 = []
list5 = []
list6 = []

import random

while True:

    goroh1 = ["iran","ghatar","chin"]

    goroh2 = ["amrika","faranse","englis"]

    goroh3 = ["alman","spania","portrghal"]

    goroh4 = ["argantin","italia","brazi"]

    
    bazi1_goroh1 = random.choice(goroh1)
    goroh1.remove(bazi1_goroh1)


    bazi1_goroh2 = random.choice(goroh2)
    goroh2.remove(bazi1_goroh2)


    bazi1_goroh3 = random.choice(goroh3)
    goroh3.remove(bazi1_goroh3)

    
    bazi1_goroh4 = random.choice(goroh4)
    goroh4.remove(bazi1_goroh4)

    list1.append(bazi1_goroh1)
    list1.append(bazi1_goroh2)

    list2.append(bazi1_goroh3)
    list2.append(bazi1_goroh4)

    print("avalin bazi:")

    print('goroh 1 ba 2',list1)

    print ('goroh 3 ba 4',list2)

    print("." * 70)


    
    
    bazi2_goroh1 = random.choice(goroh1)
    goroh1.remove(bazi2_goroh1)
    
    
    bazi2_goroh2 = random.choice(goroh2)
    goroh2.remove(bazi2_goroh2)
    
    
    bazi2_goroh3 = random.choice(goroh3)
    goroh3.remove(bazi2_goroh3)
    
    
    bazi2_goroh4 = random.choice(goroh4)
    goroh4.remove(bazi2_goroh4)
    
    list3.append(bazi2_goroh1)
    list3.append(bazi2_goroh2)
    
    list4.append(bazi2_goroh3)
    list4.append(bazi2_goroh4)
    
    print("dovomin bazi:")
    
    print('goroh 1 ba 2',list3)
    
    print ('goroh 3 ba 4',list4)
    
    print("." * 70)


    
    
    bazi3_goroh1 = random.choice(goroh1)
    goroh1.remove(bazi3_goroh1)
    
    
    bazi3_goroh2 = random.choice(goroh2)
    goroh2.remove(bazi3_goroh2)
    
    
    bazi3_goroh3 = random.choice(goroh3)
    goroh3.remove(bazi3_goroh3)
    
    
    bazi3_goroh4 = random.choice(goroh4)
    goroh4.remove(bazi3_goroh4)
    
    list5.append(bazi3_goroh1)
    list5.append(bazi3_goroh2)
    
    list6.append(bazi3_goroh3)
    list6.append(bazi3_goroh4)
    
    print("dovomin bazi:")
    
    print('goroh 1 ba 2',list5)
    
    print ('goroh 3 ba 4',list6)
    
    print("." * 70)
    break
  





    




    
    


    
    
    






    