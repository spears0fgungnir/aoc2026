import urllib.request as url
from collections import defaultdict

with open("day1.txt", "r", encoding = "utf-8") as file:
    data = file.read()

data = [int(x) for x in data.split("\n") if x];
freq = defaultdict(int)
nums = set()

for x in data:
    nums.add(x)
    freq[x] += 1

nums = sorted(nums, key = lambda x: freq[x], reverse = True)
prod = 1
for x in nums[:3]:
    prod *= x

print(nums[:3], prod)

