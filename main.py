print("Hello! I am your personal assistant.")

name = input("What is your name? ")
print(f"Nice to meet you, {name}!")

import calculator
import memory_manager

while True:
    command = input("How can I help you? ").lower().strip()

    if command == "exit":
        print("Goodbye!")
        break
    elif command == "hello" : 
        print("Hello ! how are you ؟")
    elif command == "how are you ?" :
        print ("I am fine ! thank you")
    elif command == "who are you ?" :
        print ("I am your personal assistant .")    
    elif command == "what is my name ?" :
        print(name)
    elif command == "calculator" :
        print(calculator.calculator() ) 
    elif command == "remember" :
        memory_manager.add_memory()
    elif command == "memory" : 
        memory_manager.show_memory()   
    elif command == "forget" :
        memory_manager.forget_memory() 
    else :
        print(f"You said: {command}")
