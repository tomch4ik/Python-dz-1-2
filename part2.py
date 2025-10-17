#1
players = {
    "Майкл Джордан": 198,
    "Леброн Джеймс": 206,
    "Кобі Браянт": 198
}

def add_player(name, height):
    players[name] = height

def remove_player(name):
    players.pop(name, None)

def find_player(name):
    return players.get(name, "Не знайдено")

def update_player(name, new_height):
    if name in players:
        players[name] = new_height
    else:
        print("Баскетболіста не знайдено")

add_player("Шакіл О’Ніл", 216)
update_player("Кобі Браянт", 199)
remove_player("Майкл Джордан")
print("Пошук:", find_player("Леброн Джеймс"))
print("Список:", players)

#2
dictionary = {
    "apple": "pomme",
    "book": "livre",
    "car": "voiture"
}

def add_word(eng, fr):
    dictionary[eng] = fr

def remove_word(eng):
    dictionary.pop(eng, None)

def find_word(eng):
    return dictionary.get(eng, "Не знайдено")

def update_word(eng, new_fr):
    if eng in dictionary:
        dictionary[eng] = new_fr
    else:
        print("Слово не знайдено")

add_word("sun", "soleil")
update_word("car", "auto")
remove_word("book")
print("Пошук:", find_word("apple"))
print("Словник:", dictionary)

#3
company = {
    "Іванов Іван": {
        "телефон": "123-456",
        "email": "ivan@company.com",
        "посада": "менеджер",
        "кабінет": "101",
        "skype": "ivan.ivanov"
    }
}

def add_employee(name, phone, email, position, office, skype):
    company[name] = {
        "телефон": phone,
        "email": email,
        "посада": position,
        "кабінет": office,
        "skype": skype
    }

def remove_employee(name):
    company.pop(name, None)

def find_employee(name):
    return company.get(name, "Не знайдено")

def update_employee(name, key, value):
    if name in company:
        company[name][key] = value
    else:
        print("Працівника не знайдено")

add_employee("Коваль Максим", "555-111", "koval@company.com", "інженер", "202", "maksim.koval")
update_employee("Іванов Іван", "кабінет", "105")
remove_employee("Коваль Максим")
print("Пошук:", find_employee("Іванов Іван"))
print("Список:", company)

#4
books = {
    "Кобзар": {
        "автор": "Тарас Шевченко",
        "жанр": "поезія",
        "рік": 1840,
        "сторінки": 250,
        "видавництво": "Київ"
    }
}

def add_book(title, author, genre, year, pages, publisher):
    books[title] = {
        "автор": author,
        "жанр": genre,
        "рік": year,
        "сторінки": pages,
        "видавництво": publisher
    }

def remove_book(title):
    books.pop(title, None)

def find_book(title):
    return books.get(title, "Не знайдено")

def update_book(title, key, value):
    if title in books:
        books[title][key] = value
    else:
        print("Книгу не знайдено")

add_book("Лісова пісня", "Леся Українка", "драма", 1911, 300, "Львів")
update_book("Кобзар", "рік", 1845)
remove_book("Лісова пісня")
print("Пошук:", find_book("Кобзар"))
print("Колекція:", books)


