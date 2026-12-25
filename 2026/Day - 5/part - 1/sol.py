def buttons(line: str) -> list[tuple]:
    arr = []
    for t in line:
        t = t[1:-1]

        match t:
            case "oct":
                arr.append(("oct",None))
            case "bksp":
                arr.append(("bksp",None))
            case t if "->" in t:
                a,b = t.replace("->"," ").split(" ")
                arr.append(("rep",(a,b)))
            case t if "/" in t:
                a = int(t[1:])
                arr.append(("div",a))
            case t if "*" in t:
                a = int(t[1:])
                arr.append(("mul",a))
            case t:
                arr.append(("dig",int(t)))
    return(arr)

def apply_button(value: int, button: tuple) -> int:
    match button:
        case ("dig", a):
            # [A] appends A, except 0 is replaced outright
            return a if value == 0 else int(f"{value}{a}")
        case ("mul", a):
            return value * a
        case ("div", a):
            return value // a
        case ("rep", (a, b)):
            return int(str(value).replace(a, b))
        case ("oct",None):
            return int(format(value, "o"))
        case ("bksp",None):
            return value // 10
    raise ValueError(f"unknown button: {button}")

def micro() -> int:
    with open(r"2026\Day - 5\input.txt") as f:
        button_list = buttons(f.read().split())
        screen = 0
        total = set()
        n = len(button_list)
        for i in range(n):
            for j in range(n):
                for k in range(n):   
                    screen = apply_button(screen, button_list[i])
                    screen = apply_button(screen, button_list[j])
                    screen = apply_button(screen, button_list[k])
                    total.add(screen)
                    screen = 0
    return sum(total)
print(micro())