def fahranheit_to_celsius(fahranheit):
    celsius = (fahranheit - 32) * 5/9
    return celsius


def main():
    fahranheit = float(input("Enter A Value In Fahranheit: "))
    celsius = fahranheit_to_celsius(fahranheit)
    print("Temperature in celsius", celsius, "C")

main()
