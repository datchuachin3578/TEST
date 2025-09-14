d, m, y = map(int, input().split("/"))

# kiểm tra năm nhuận
if (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0):
    feb = 29
else:
    feb = 28

if m in [1,3,5,7,8,10,12]:
    max_day = 31
elif m in [4,6,9,11]:
    max_day = 30
elif m == 2:
    max_day = feb
else:
    max_day = 0  # tháng sai

if y >= 1900 and 1 <= m <= 12 and 1 <= d <= max_day:
    print("YES")
else:
    print("NO")
