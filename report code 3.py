with open("data.txt","W") as f :
    f.write("Hello, World!\n")
    with open ("data.txt","a")as f:
        f.write("This is a new line.\n")
        with open("data.txt","r")as f:
            print(f.read())
