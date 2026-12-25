def add_memory() :  
    remember = input('what should I remember ? : ').lower().strip()
    if remember :
        with open ("memory.txt" , "a") as file :
            information = file.write( "\n" + remember)
            print("Saved successfully!")
    else :
        print("You can't save an empty memory!")

def show_memory() :
    try :
        with open ("memory.txt" , "r") as file :
            information = file.read().strip()
            memories = information.splitlines()
            if information :
                for number , memory in enumerate(memories, start=1) :
                   print (number, memory)
            else :
             print ("your memory is empty !")
    except FileNotFoundError :
        print ("Memory file not found!")

def forget_memory () :
   while True :
    making_sure = input("are you sure you want to delet ? (yes or no) : ").lower().strip()
    if making_sure == 'yes' :
      all_part = input("do you want to delet all or part of it ?").lower().strip()
      if all_part == "all" :
         with open ("memory.txt" , "w") as file :
          print("memory is empty now ! ")
          break
      elif all_part == "part" : 
            with open ("memory.txt" , "r") as file :
             information = file.read().strip()
             memories = information.splitlines()
             for number , memory in enumerate(memories, start=1) :
               print (number, memory)
            try :    
             which_line = int(input("which line do you want to delet ?")).strip()
             memories.pop(which_line - 1) 
             result = "\n".join(memories)
             with open ("memory.txt " , "w") as file :
              information = file.write(result)
             print ("it's done ! ")
             break
            except ValueError :
             print ("please enter a number ! ")
            continue
      else :   
         print (" please just enter all or part !  ")  
    elif making_sure == 'no' :
      print("ok i didn't delet the memory")
      break
    else :
      print("pleasr enter yes or no !")   
      continue