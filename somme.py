


print(" Bienvenue sur notre App")


while True: 
            try:
                numberMarks= input("Entrez le nombre de note: ")
            except ValueError : 
                    print("Error : entre une valeur exacte ")
                
            if numberMarks.isdigit():
                    convertMarks = int(numberMarks) 
                    break
            elif numberMarks<0:
                print ("ERROR")
            else:    
                    print("entrez un entier")
                    
                    
BACliste=[]

while True:
    for i in range(convertMarks+1):

        try:
                Saisie= int(input("Entrez la Note"))
        except ValueError:
            print('ERROR')    
        if 0<= Saisie <=20:
            BACliste.append(Saisie)
            
            
        else  :
            print("Error") 
            
        

    print(f"{sum(BACliste)/convertMarks}")       
       
       
       
       
                    
                


        
                 