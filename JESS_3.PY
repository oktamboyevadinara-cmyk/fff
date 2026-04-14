def Minmax(X, Y):
    if X < Y:
        return X, Y
    else:
        return Y, X

# 4 marta chaqirib a, b, c, d ichidan min va max ni topish
a, b, c, d = 15, 2, 48, 10
# Kichigini tartiblash orqali topish
min_val, temp1 = Minmax(a, b)
min_val, temp2 = Minmax(min_val, c)
min_val, _ = Minmax(min_val, d)

# Kattasini topish
max_val, temp3 = Minmax(a, b)
temp3, max_val = Minmax(temp3, c)
temp3, max_val = Minmax(max_val, d)

print(f"Eng kichigi: {min_val}, Eng kattasi: {max_val}")