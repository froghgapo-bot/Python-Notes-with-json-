import json, time


class Note:
    def __init__(self) -> None:
        self.note = {}
        self.save()
    
    def get(self) -> any:
        return self.note
    
    def write(self, context: str, index: str) -> int:
        if index == "" or context == "":
            return "введи нормально"
        data = self.get()
        self.note = json.loads(data)
        self.note[index] = context
        self.save()

    
    def remove(self, index: str) -> str:
        if index == "":
            return "введи нормально"
        
        data = self.get()
        self.note = json.loads(data)

        for i, primary in enumerate(self.note):
            if primary == index:
                text = f"удалена заметка {i} со списка.."
                self.note.pop(index, None)
                self.save()
                return text
        self.save()
        return "заметка не найдена"

    def redaction(self, index: str, newdata: str) -> str:
        if newdata == "" or index == "":
            return "введи нормально"
        
        data = self.get()
        self.note = json.loads(data)

        for i, primary in enumerate(self.note):
            if primary == index:
                self.note[primary] = newdata
                self.save()
            return f"изменено на {newdata}"
        
        self.save()
        return "заметка не найдена"

    def save(self):
        try:
            self.note = json.dumps(self.note)
        except:
            print("всё крашнулось нахуй")



print("Доступные действия:" \
"показать все " \
"добавить заметку " \
"удалить заметку " \
"редактировать заметку " \
"выход ",)

user = Note()

while True:
    time.sleep(1)
    x = input("выберите действие:")
    if x == "показать все":
        data = user.get()
        loaded = json.loads(data)
        print(loaded)

    elif x == "добавить заметку":
        data = input("введите вашу заметку")
        index = input("введите индекс")
        if data == "" or index == "":
            print("введи нормально")
        user.write(context=data, index=index)
        print(f"добавлена заметка: {data} под индексом: {index}")

    elif x == "удалить заметку":
        index = input("введите индекс желаемой заметки..")
        response = user.remove(index=index)
        print(response)
    elif x == "редактировать заметку":
        index = input("введите индекс")
        content = input("введите новый контент")
        user.redaction(index=index, newdata=content)
    elif x == "выход":
        data = user.get()
        loaded = json.loads(data)
        print(f"финальный список: {loaded}")
        break
    else:
        print("неизвестная команда")
