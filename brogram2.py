import time 
import os 

def clr():
 if os.name == 'nt':
  os.system('cls')
 else :
  os.system('clear') 
 


class Gym:

 def __init__(self,first_name,last_name,id,status):
 
  self.first_name = first_name
  self.last_name = last_name
  self.id = id
  self.status = status
  
 def run(self):
  print('frist name:',self.first_name)
  print('last name is:',self.last_name)
  print('your id :',self.id)
  print('your status is :',self.status)
  
def add():

 first_name = input('inter your first name:')
 last_name = input('inter your last name:')
 id = input('you id :')
 v = input('enter status:')
 if v == 'active':
  status = 'active'
 elif v == 'unactive' or len(v) == 0 :
  status = 'unactive' 
 else:
  print('iam sorry your choice not anvild (so we wtite unactive thinkyou)')
  time.sleep(3)
  status = 'unactive'
 return Gym(first_name,last_name,id,status)  



 
finsh = []


while True :
 print('1.Add new member.')
 print('2.Display all member.')
 print('3.search for a member.') 
 print('4.Exit.')
 
 
 ask = input('\nEnter your choice:')
 print('\n')
 
 if ask == '1':
  clr()
  opject1 = add() 
  
  finsh.append(opject1)
  print('\nmember added successfully')
  time.sleep(1)
  clr()

 elif ask == '2':
  print('loding.....')
  time.sleep(3)
  for i in finsh :
   i.run()
   print('----------------\n')
   
   
   
 elif ask == '3':
  clr()
  print('search bt :')  
  print('1.membership (ID)')
  print('2.first name (name)')
  print('3.membership (status)')
  print('--------------\n')
  T = input('enter your choice:')
 
  if T == '1':
   clr()
   idd = input('enter the id:') 
   found = False
   for member in finsh:
    if member.id == idd:
      member.run()
      found = True  
   if not found:
    print("Member not found.")
   print('--------------------\n')	 
	 
	 

  elif T == '2':
   clr()
   name = input('enter the farst name:') 
   found = False
   for i in finsh:
    if i.first_name == name :
     i.run()
     found = True
   if not found:
     print("Member not found.")	
   print('--------------------\n')		  
   
  elif T == '3':
   clr()
   stat = input('enter the status:')
   found = False
   for i in finsh:
    if i.status == stat:
     i.run()
     found = True
   if not found:
    print(	"Member not found.")
   print('--------------------\n')	
   
  else:
   print('iam sorry your choice not anvild')
   time.sleep(3)
   clr()    

 elif ask == '4':
  time.sleep(2)
  clr()
  print('EXit...') 
  break 
 else:
  print('iam sorry your choice not anvild')
  time.sleep(3)
  clr()  