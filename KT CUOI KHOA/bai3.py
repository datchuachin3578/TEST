name = input() .split()

ho = name[0]

ten = name[-1]

print("Ho:", ho)

if len(name) > 2:
    ten_dem = ""
    for i in range(1, len(name)-1):
        ten_dem += name[i] + " "
    print("Ten dem:", ten_dem.strip())

# In tên
print("Ten:", ten)
