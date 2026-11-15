#dictionary = { ключ1:значение1, ключ2:значение2, ....}

#Создание словаря
# users = {1: "Tom", 2: "Bob", 3: "Bill"}
# emails = {"tom@gmail.com": "Tom", "bob@gmai.com": "Bob", "sam@gmail.com": "Sam"}
# objects = {1: "Tom", "2": True, 3: 100.6}
# objects = {}
# objects = dict()

#Преобразование списка в словарь
# users_list = [
#     ["+111123455", "Tom"],
#     ["+384767557", "Bob"],
#     ["+958758767", "Alice"]
# ]
# users_dict = dict(users_list)
# print(users_dict)
#
# users_tuple = (
#     ("+111123455", "Tom"),
#     ("+384767557", "Bob"),
#     ("+958758767", "Alice")
# )
# users_dict = dict(users_tuple)
# print(users_dict)


#Получение и изменение значений
# users = {
#     "+11111111": "Tom",
#     "+33333333": "Bob",
#     "+55555555": "Alice"
# }

# получаем элемент с ключом "+11111111"
#print(users["+11111111"])  # Tom

# установка значения элемента с ключом "+33333333"
#users["+33333333"] = "Bob Smith"
#print(users["+33333333"])

#Добавление  нового ключа
#users["+4444444"] = "Sam"

# Если ключа нет, то будет сгенерировано сообщение об ошибке
#user = users["+4444444"]

# key = "+4444444"
# if key in users:
#     user = users[key]
#     print(user)
# else:
#     print("Элемент не найден")


#Метод get()
# user1 = users.get("+55555555")
# print(user1)
# user2 = users.get("+33333333", "Unknown user")
# print(user2)
# user3 = users.get("+44444444", "Unknown user")
# print(user3)

#Удаление элемента из словаря
# users = {
#     "+11111111": "Tom",
#     "+33333333": "Bob",
#     "+55555555": "Alice"
# }
#
# del users["+55555555"]
# print(users)
#
# key = "+55555555"
# if key in users:
#     del users[key]
#     print(f"Элемент с ключом {key} удален")
# else:
#     print("Элемент не найден")

# users = {
#     "+11111111": "Tom",
#     "+33333333": "Bob",
#     "+55555555": "Alice"
# }
# key = "+55555555"
# user = users.pop(key)
# print(user)
#
# user = users.pop("+4444444", "Unknown user")
# print(user)

#Объединение словарей
# users = {"+1111111": "Tom", "+3333333": "Bob"}
#
# users2 = {"+2222222": "Sam", "+6666666": "Kate"}
# users.update(users2)
#
# print(users)
# print(users2)

#Перебор словаря
# users = {
#     "+11111111": "Tom",
#     "+33333333": "Bob",
#     "+55555555": "Alice"
# }
# for key in users:
#     print(f"Phone: {key}  User: {users[key]} ")

users = {
    "+11111111": "Tom",
    "+33333333": "Bob",
    "+55555555": "Alice"
}
# for key, value in users.items():
#     print(f"Phone: {key}  User: {value} ")

# for key in users.keys():
#     print(key)
#
# for value in users.values():
#     print(value)

#Словарь словарей
# users = {
#     "Tom": {
#         "phone": "+971478745",
#         "email": "tom12@gmail.com"
#     },
#     "Bob": {
#         "phone": "+876390444",
#         "email": "bob@gmail.com",
#         "skype": "bob123"
#     }
# }
#
# old_email = users["Tom"]["email"]
# users["Tom"]["email"] = "supertom@gmail.com"
# print(users["Tom"])