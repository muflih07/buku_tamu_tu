while True:
    bilangan = int(input("Input bilangan positif (-1 untuk stop): "))
    
    if bilangan == -1:
        break 
    
    if bilangan < 0:
        continue 
    
    print("Bilangan yang diinput adalah:", bilangan)
else:
    print("Perulangan berhenti")
