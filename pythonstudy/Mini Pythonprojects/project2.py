def convert_to_fahranheit(celsius):
  fahranheit = (celsius * 9/5) + 32
  return fahranheit

def main():
  celsius = float(input("Enter a value in celsius: "))
  fahranheit = convert_to_fahranheit(celsius)
  print("Temperature in fahranheit", fahranheit, "F")

main()