def check_login(username, password):
    # Giả lập logic kiểm tra: user='admin', pass='123'
    if username == "admin" and password == "123":
        return 2
    else:
        return 0

if __name__ == "__main__":
    # Test nhanh một trường hợp đúng để in ra số 2
    result = check_login("admin", "123")
    print(result)
