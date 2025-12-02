#Call print() on a message and assign it to a variable:

#v = print("Hello")

#Print v and observe its value.

import sys

def main():

    v = print("Hello")

    print(v)

    #print("Hello") prints Hello

    #print() returns the value None and then when variable v is printed it returns None since print() is only used to display messages not store them.

    return 0

if __name__ == '__main__':

    sys.exit(main())