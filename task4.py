def m(s):
    a = sorted(s, key=lambda x: (-x[1], x[0].lower()))
    return a
def main():
    b = [("Борис", 80), ("анна", 95), ("Вера", 80), ("Глеб", 95)]
    print(m(b))
    print(b)
    print(m([]))
if __name__ == "__main__":
    main()