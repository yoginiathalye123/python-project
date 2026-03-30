try:
    x=10/2
except ZeroDivisionError:
    print("can not divide")
else:
    print("Division successfully")
finally:
    print("always run")