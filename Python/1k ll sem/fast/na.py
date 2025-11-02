# # Задане 1
# class User:
#     def __init__(self, name):
#         self.name = name

#     def skip_ads(self):
#         return False

# class PremiumUser(User):
#     def skip_ads(self):
#         return True

# user = User("Иван")
# premium_user = PremiumUser("Петр")

# print(user.skip_ads())
# print(premium_user.skip_ads())

# # Задание 2
# class Counter:
#     def __init__(self, start=0):
#         self.value = start

#     def inc(self, n=1):
#         self.value += n

#     def dec(self, n=1):
#         self.value = max(self.value - n, 0)

# class NonDecCounter(Counter):
#     def dec(self, n=1):
#         pass

# class LimitedCounter(Counter):
#     def __init__(self, start=0, limit=10):
#         super().__init__(start)
#         self.limit = limit

#     def inc(self, n=1):
#         self.value = min(self.value + n, self.limit)

# counter = Counter(5)
# non_dec_counter = NonDecCounter(5)
# limited_counter = LimitedCounter(5, 10)

# counter.inc(3)
# print(counter.value)
# counter.dec(2)
# print(counter.value)

# non_dec_counter.inc(3)
# print(non_dec_counter.value)
# non_dec_counter.dec(2)
# print(non_dec_counter.value)

# limited_counter.inc(3)
# print(limited_counter.value)
# limited_counter.inc(5)
# print(limited_counter.value)
# limited_counter.dec(2)
# print(limited_counter.value)

# Задание 3
class BasicPlan:
    can_stream = True
    can_download = True
    has_SD = True
    has_HD = False
    has_UHD = False
    num_of_devices = 1
    price = "$8.99"

class SilverPlan(BasicPlan):
    has_HD = True
    num_of_devices = 2
    price = "$12.99"

class GoldPlan(BasicPlan):
    has_HD = True
    has_UHD = True
    num_of_devices = 4
    price = "$15.99"

basic = BasicPlan()
silver = SilverPlan()
gold = GoldPlan()

print("Basic Plan:")
print(f"Can Stream: {basic.can_stream}")
print(f"Can Download: {basic.can_download}")
print(f"Has SD: {basic.has_SD}")
print(f"Has HD: {basic.has_HD}")
print(f"Has UHD: {basic.has_UHD}")
print(f"Number of Devices: {basic.num_of_devices}")
print(f"Price: {basic.price}")
print()

print("Silver Plan:")
print(f"Can Stream: {silver.can_stream}")
print(f"Can Download: {silver.can_download}")
print(f"Has SD: {silver.has_SD}")
print(f"Has HD: {silver.has_HD}")
print(f"Has UHD: {silver.has_UHD}")
print(f"Number of Devices: {silver.num_of_devices}")
print(f"Price: {silver.price}")
print()

print("Gold Plan:")
print(f"Can Stream: {gold.can_stream}")
print(f"Can Download: {gold.can_download}")
print(f"Has SD: {gold.has_SD}")
print(f"Has HD: {gold.has_HD}")
print(f"Has UHD: {gold.has_UHD}")
print(f"Number of Devices: {gold.num_of_devices}")
print(f"Price: {gold.price}")