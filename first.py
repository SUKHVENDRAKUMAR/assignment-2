def my_deco(fun):
    def time_deco():
        import time
        print(time.ctime())
        fun()

    return time_deco


@my_deco
def log():
    print("login page")

log()