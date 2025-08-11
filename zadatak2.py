def enumerate_strings(strings: list[str]):
    if len(strings) < 20:
        raise ValueError(f"Lista mora sadržavati najmanje 20 elemenata. Trenutno ih ima {len(strings)}")

    for index, string in enumerate(strings, 1):
        if string:
            print(f"{index}. {string}")
        else:
            print(f"{index}. <prazan string>")

    print("=" * 30)


if __name__ == "__main__":
    enumerate_strings([f"string{i}" for i in range(25)])
    enumerate_strings([
        "Python", "Java", "JavaScript", "C++", "",
        "Ruby", "Go", "Swift", "Kotlin", "Rust",
        "PHP", "C#", "TypeScript", "Scala", "Perl",
        "Haskell", "Lua", "R", "MATLAB", "SQL"
    ])
    enumerate_strings(["aaa"])
    enumerate_strings([])
