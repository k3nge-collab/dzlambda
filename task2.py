def p(l):
    a, b, c = l.partition("|")
    d, e, f = c.partition("|")
    a = a.strip()
    d = d.strip()
    f = f.strip()
    if b == "" or e == "" or a == "" or d == "" or f == "":
        return None
    if not f.isdigit():
        return None
    g = int(f)
    if g <= 0:
        return None
    return (a.upper(), d, g)
def main():
    print(p(" bk-12 | Тетрадь | 4 "))
    print(p(" pen-1|Ручка|0"))
    print(p("a-3|Ластик|два"))
    print(p("x-2|Папка"))
if __name__ == "__main__":
    main()