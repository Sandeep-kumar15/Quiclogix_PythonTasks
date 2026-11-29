import random
print("GUESS THE WORD")
print("max attempt is 6 do you want to play?")
print("press y/Y for play and n/N for exit")
c=input("enter your choice:")
if c=="Y" or c=="y":
    print("word=****")
    word=["tony", "star", "capt", "aman", "iron"]
    ch=random.choice(word)

    shown=["*"]* len(ch)
    guessed=[]
    attempts=6
    while attempts>0 and "*" in shown:
        
        print("Attempts left:", attempts)
    
    
        g1=input("guess a letter:").strip().lower()
        if len(g1)!=1:
            print("please enter exactly one letter:")
            continue
        if g1 in guessed:
            print("you already guessed that letter.")
            continue
        guessed.append(g1)
        if g1 in ch:
            for i, let in enumerate(ch):
      
        
                if g1==let:
                    shown[i]=let
            print("correct!")
        else:
            attempts -=1
            print("wrong!", attempts)
            
                
           
        print("\nword:", "".join(shown))
    if "*" not in shown:
        print("Congratulation You Won!")
    else:
        print(f"You lost! The word was '{ch}'.")
        
elif c=="N" or c=="n":
    print("exit")
    
