#과제 11

a = list(map(int, input("숫자 5개를 입력하세요: ").split()))
print(a)

#과제 11

my_list = list(map(int, input("숫자 5개를 입력하세요: ").split()))
char = input("추가할 문자를 입력하세요: ")
my_list.append(char)

print(my_list)

#과제 12

a = list(map(int, input("숫자 5개를 입력하세요: ").split()))
del a[-2:]
print(a)

#과제 13

a = list(map(int, input("숫자 5개를 입력하세요: ").split()))

for index, value in enumerate(a, start=101):
    print(index, value)
    
 #과제 14

a = [10, 20, 30, 40, 30, 20, 10]

count_20 = a.count(20)

print(count_20)

#과제 15

nums = list(map(int, input("숫자 10개를 입력하세요: ").split()))

min_num = min(nums)
max_num = max(nums)

print("최솟값:", min_num)
print("최댓값:", max_num)

# 과제 16

nums = list(map(int, input("숫자 10개를 입력하세요: ").split()))

max_num = max(nums)
min_num = min(nums)

total = sum(nums) - max_num - min_num

print("최댓값:", max_num)
print("최솟값:", min_num)
print("최댓값과 최솟값을 제외한 합:", total)

#17 과제

a = [10, 20, 30, 40, 30, 20, 10]
a = [x for x in a if x != 20]
print(a)

#과제 18

a = [x for x in range(1, 6)]
print(a)

#과제 19

a = [x for x in range(1, 21) if x % 2 != 0]
print(a)

#과제 20

start, end = map(int, input().split())

powers = [2**i for i in range(start, end + 1)]

del powers[1]
del powers[-2]

print(powers)

#21

text = input("문자열을 입력하세요: ")

new_text = text.replace("Hello", "Hi")

print(new_text)

#22

chars = input("문자 4개를 입력하세요 (공백으로 구분): ").split()

result = '/'.join(chars)

print(result)

#23

last_name = input("성을 영어로 입력하세요: ")
last_name = last_name.lower()
print(f"{last_name:>10}")

#24

prices_str = input("가격을 세미콜론(;)으로 구분하여 입력하세요: ")
prices = prices_str.split(';')
prices = [p for p in prices if p]

prices = list(map(int, prices))
prices.sort(reverse=True)

for price in prices:
    print(f"{price:>9}")