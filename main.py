from tools import say_hello, add, multiply

history = []
while True:
    cmd = input("指令> ").strip()
    if cmd == "退出":
        break
    if cmd == "历史":
        print(history or "暂无记录")
        continue
    if cmd == "你好":
        reply = say_hello()
    elif cmd in ("加法", "乘法"):
        try:
            a = int(input("数字 A> "))
            b = int(input("数字 B> "))
        except ValueError:
            print("请输入整数")
            continue
        if cmd == "加法":
            reply = add(a, b)
        else:
            reply = multiply(a, b)
    else:
        print("请输入你好、加法、乘法、历史或退出")
        continue
    print(reply)
    history.append((cmd, reply))
