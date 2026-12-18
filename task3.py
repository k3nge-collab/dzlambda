def s(c):
    a = list(filter( lambda x: x.strip().upper().startswith("ORD-")
 and len(x.strip()) == 8 and x.strip()[4:].isdigit(),c))
    b = []
    for c in a:
        b.append(c.strip().upper())
    return b
def main():
    print(s([" ord-0123 ", "ORD-77", "abc-1234", "Ord-9981", "ORD-12A4"]))
    print(s([]))
if __name__ == "__main__":
    main()