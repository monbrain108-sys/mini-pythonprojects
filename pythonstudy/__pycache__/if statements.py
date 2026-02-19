is_male = False
is_tall = False
if is_male and is_tall:
    print("You are a tall male")
elif not(is_male) and is_tall:
    print("You are not a male but You are tall")

elif is_male and not(is_tall):
    print("You are a male but not tall ")


else:
    print("You are a not a male and not tall")
