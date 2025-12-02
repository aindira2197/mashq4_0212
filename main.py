#1 - misol
roy7 = ["tom", "bob", "ella", "smile"]
res7 = list(map(lambda soz: soz[::-1], roy7))
print(res7)

#2 - misol
roy8 = [1, 2, 3, 4, 5]
res8 = list(map(lambda son: son ** 3, roy8))
print(res5)

#3 - misol
roy9 = ["tom", "bob", "ella", "smile"]
res9 = list(map(lambda soz: soz[0], roy9))
print(roy9)

#4 - misol
roy10 = [1, 2, 3, 4, 5]
res10 = list(map(lambda son: 'Juft' if son%2 == 0 else 'Toq', roy10))
print(res10)

#5 - misol
roy_1 = [1, 2, 3, 4, 5]
roy_2 = [1, 2, 3, 4, 5]
res11 = list(map(lambda a, b: a+b, roy_1, roy_2))
print(res11)

#6 - misol
roy12 = [1, 2, 3, 4, 6, 6]
res12 = list(map(lambda son: son ** int(input()), roy12))
