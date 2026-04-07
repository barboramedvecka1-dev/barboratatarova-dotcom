books = [
    {
        "name": "Pán prstenů: Společenstvo prstenu",
        "price": 500,
        "author": "J.R.R. Tolkien",
        "publication_year": 1954,
    }
]
# 1: Přidej do proměnné 'books' 2 libovolné knihy, údaje mohou být libovolné. Vypiš list.

# 2. Změň cenu jedné libovolné knihy. Vypiš list.

# 3. Odstraň nějakou knihu. Vypiš list.

# 4. Vypiš celkový počet knih v listu.

# Bonusový úkol (dobrovolné): Přidej 1 knihu pomocí uživatelského vstupu (https://www.w3schools.com/python/ref_func_input.asp)

books.append(
    {
        "name": "Vojna a mier",
        "price": 400,
        "author": "Lev Nikolajevic Tolstoj",
        "publication_year": 1869,

    }
)
books.append(
    {
        "name": "Zlo4in a trest",
        "price": 250,
        "author": "Fiodor Michajlovic Dostojevskij",
        "publication_year": 1866,
    }
)

print(books)

# 2. Změň cenu jedné libovolné knihy. Vypiš list.
books[1]["price"]=100
print(books)

# 3. Odstraň nějakou knihu. Vypiš list.
books.remove(books[1])
print(books)

# 4. Vypiš celkový počet knih v listu.
print(len(books))

