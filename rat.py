# Right-Aligned Rectangle Pattern

n=5#n is the variable holding the integer type number as 5
for i in range(n):#i is used to indicate the row numbers
    for j in range(n-i): #j is used to ptint the spaces
        print(" ",end="")
    for j in range(1,5):#j is used to print stars from 1 to 4
        print(" * ",end ="")
    print()#print function is used to break the line  after printing stars
#the output is
    '''
      
      *  *  *  * 
     *  *  *  * 
    *  *  *  * 
   *  *  *  * 
  *  *  *  * 
    
    
    '''