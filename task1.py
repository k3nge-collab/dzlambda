def c(t):
    t = t.title()
    t = t.strip()
    names_list = t.split()
    result = ", ".join(names_list)
    return result
def main():
    print(c(" аННА иВАН МАРИЯ "))
    print(c(" пЕТР "))
    print(c(" "))
if __name__ == "__main__":
    main()