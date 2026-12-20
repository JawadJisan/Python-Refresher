name = ""
print(name or "guest")         # guest: `or` returns the first truthy operand
print("Ada" or "guest")        # Ada
print(0 and 1 / 0)             # 0: the right side never runs, no ZeroDivisionError

day = "mon"
print(day == "sat" or "sun")   # 'sun' (truthy!), the classic bug
print(day in ("sat", "sun"))   # False, the fix

user = None
if user and user.is_admin:     # guard: stops at `user`, never touches .is_admin
    print("admin")
print("no crash")
