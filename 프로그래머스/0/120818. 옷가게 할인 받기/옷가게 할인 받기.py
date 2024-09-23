def solution(price):
    if 100000 <= price < 300000:
        return int(price * 95 / 100)
    elif 300000 <= price < 500000:
        return int(price * 90 / 100)
    elif 500000 <= price <= 1000000:
        return int(price * 80 / 100)
    else:
        return price
