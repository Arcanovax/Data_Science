import sys

def checker():
    if len(sys.argv) > 2:
        raise AssertionError("more than one argument is provided")
    if len(sys.argv) == 1:
        return
    try:
        val = int(sys.argv[1])
    except Exception:
        raise AssertionError("argument is not an integer")
    
    if val%2 == 0:
        print("I'm Even.")
    else:
        print("I'm Odd.")

def main():
    try:
        checker()
    except Exception as e:
        print(f"{e.__class__.__name__}: {e}")
        

    

if __name__ == '__main__':
    main()