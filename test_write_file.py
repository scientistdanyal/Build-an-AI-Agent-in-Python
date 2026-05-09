from functions.write_file import write_file


def test():
    result = write_file("calculator", "lorem.txt", "Hello, world!")
    print(result)

    result = write_file("calculator", "pkg/test.txt", "Hello, world!")
    print(result)

    result = write_file("calculator", "/temp/temp.txt", "Hello, world!")
    print(result)

if __name__ == "__main__":
    test()