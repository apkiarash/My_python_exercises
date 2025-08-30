import random

#   اولین کار این هست که تعداد ورودی ها را بگیریم
n_participants = int(input("تعداد شرکت‌کننده‌ها: "))
n_winners = int(input("تعداد برنده‌ها: "))

if n_winners <= 0 or n_participants <= 0:
    print(" تعداد شرکت کننده ها و برنده ها منطقا نباید صفر باشد ")
    exit()

if n_winners > n_participants:
    print("تعداد برنده‌ها طبیعتا نباید از شرکت‌کننده‌ها بیشتر باشد.")
    exit()

# یک مجموعه از شماره ها میسازیم
pre = "09"
numbers = set()
while len(numbers) < n_participants:
    numbers.add(f"{pre}{random.randint(100_000_000, 999_999_999)}")

phone_numbers = list(numbers)

#  قرعه‌کشی بدون تکرار انجام می شود
winners = random.sample(phone_numbers, k=n_winners)

#   برنده‌ها به‌ ترتیب قرعه‌کشی نشان میدهیم
for idx, w in enumerate(winners, start=1):
    masked = f"{w[:4]}***{w[-3:]}"   
    print(f"{idx}. {masked}")
