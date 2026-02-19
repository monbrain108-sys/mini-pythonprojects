def conert_to_fahranheit(celsius):
    fahranheit = (celsius * 9/5) + 32
    return celsius


def main():
    celsius = float(input("Enter Value in Celsius: "))
    fahranheit = conert_to_fahranheit(celsius)
    print("celsius to fahranheit",fahranheit, "F")

main()