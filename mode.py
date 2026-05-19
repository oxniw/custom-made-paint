import subprocess


lis = {"pc":"paintchange",
       "of":"openfile"}
while True:
    userinput= input("of(openfile),pc(paintchange),exit:")
    if userinput in lis:
        subprocess.Popen(["start", "cmd", "/c", "python", f"mode/{lis[userinput]}.py"], shell=True)
        break
    elif userinput == "exit":
        exit()
    else:
        print("text in list")
        continue


