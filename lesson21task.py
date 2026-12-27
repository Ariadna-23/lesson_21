class Contact: # Список контактов - основная версия"
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

    def __str__(self):
        return f"{self.name}: {self.phone}"

class ContactBook:
    def __init__(self):
        self.contacts = {}

    def add_contact(self, name, phone):
        self.contacts[name] = Contact(name, phone)
        print(f"Контакт '{name}' добавлен.")

    def show_all(self):
        if len(self.contacts) == 0:
            print("Список контактов пуст.")
        else:
            print("Список контактов:")
            for contact in self.contacts.values():
                print(contact)

    def find_contact(self, name):
        if name in self.contacts:
            contact = self.contacts[name]
            print(f"Контакт '{contact.name}': {contact.phone}")
        else:
            print(f"Контакт '{name}' не найден")

    def update_contact(self, name, new_phone):
        if name in self.contacts:
            self.contacts[name].phone = new_phone
            print(f"Контакт '{name}' изменен на номер {new_phone}")
        else:
            print(f"Контакт '{name}' не найден")

    def delete_contact(self, name):
        if name in self.contacts:
            del self.contacts[name]
            print(f"Контакт '{name}' удален")
        else:
            print(f"Контакт '{name}' не найден")


book = ContactBook()

while True:
    print("\nМеню:")
    print("1 - Добавить контакт")
    print("2 - Просмотреть все контакты")
    print("3 - Найти контакт")
    print("4 - Изменить контакт")
    print("5 - Удалить контакт")
    print("6 - Выход")

    choice = input("Выберите действие: ").strip()

    if choice == "1":
        name = input("Имя: ").strip()
        phone = input("Номер телефона: ").strip()
        book.add_contact(name, phone)
    elif choice == "2":
        book.show_all()
    elif choice == "3":
        name = input("Имя для поиска: ").strip()
        book.find_contact(name)
    elif choice == "4":
        name = input("Имя контакта для изменения: ").strip()
        if name in book.contacts:
            new_phone = input("Новый номер телефона: ").strip()
            book.update_contact(name, new_phone)
        else:
            print(f"Контакт '{name}' не найден")
    
    elif choice == "5":
        name = input("Имя для удаления: ").strip()
        book.delete_contact(name)
    elif choice == "6":
        print("Выход из программы.")
        break
    else:
        print("Неверный выбор. Введите число от 1 до 6.")