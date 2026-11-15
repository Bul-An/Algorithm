#Создание множества

# users = {"Tom", "Bob", "Alice", "Tom"}
# print(users)
#
# users = set()
#
# people = ["Mike", "Bill", "Ted"]
# users = set(people)
# print(users)

#Количество элементов в множестве
# users = {"Tom", "Bob", "Alice"}
# print(len(users))


#Добавление элементов
# users = set()
# users.add("Sam")
# print(users)


#Удаление элементов
# users = {"Tom", "Bob", "Alice"}
#
# user = "Tom"
# if user in users:
#     users.remove(user)
# print(users)


#discard не вызывает прерывание работы программы, если элемента нет в множестве
# users = {"Tom", "Bob", "Alice"}
#
# users.discard("Tim")
# print(users)
#
# users.discard("Tom")
# print(users)


#Перебор элементов множества
# users = {"Tom", "Bob", "Alice"}
#
# for user in users:
#     print(user)


#Объединение множеств
# users = {"Tom", "Bob", "Alice"}
# users2 = {"Sam", "Kate", "Bob"}
#
# users3 = users.union(users2)
# print(users3)


#Пересечение множеств
# users = {"Tom", "Bob", "Alice"}
# users2 = {"Sam", "Kate", "Bob"}
#
# users3 = users.intersection(users2)
# print(users3)


#Разность множеств
# users = {"Tom", "Bob", "Alice"}
# users2 = {"Sam", "Kate", "Bob"}
#
# users3 = users.difference(users2)
# print(users3)
# print(users - users2)


#Симметичная разность
# users = {"Tom", "Bob", "Alice"}
# users2 = {"Sam", "Kate", "Bob"}
#
# users3 = users.symmetric_difference(users2)
# print(users3)  # {"Tom", "Alice", "Sam", "Kate"}


#Проверка на подмножество

# users = {"Tom", "Bob", "Alice"}
# superusers = {"Sam", "Tom", "Bob", "Alice", "Greg"}
#
# print(users.issubset(superusers))
# print(superusers.issubset(users))

#Проверка на покрывающее множество
# users = {"Tom", "Bob", "Alice"}
# superusers = {"Sam", "Tom", "Bob", "Alice", "Greg"}
#
# print(users.issuperset(superusers))
# print(superusers.issuperset(users))
