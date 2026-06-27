import sys

type = sys.argv[1]

if type == "t2.micro":
    print("2 dollars")
elif type == "t2.medium":
    print ("4 dollars")
elif type == "t2.xlarge":
    print ("8 dollars")
else:
    print("Wrong")
    