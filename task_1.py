# Исходная строка с временными значениями
time_string = '1h 45m,360s,25m,30m 120s,2h 60s'

# Заменяем все запятые на пробелы для удобства разделения
time_string = time_string.replace(',', ' ')

# Разделяем строку по пробелам
time_values = time_string.split()

total_minutes = 0

for value in time_values:
    if 'h' in value:
        # Если значение содержит символ h, то это часы
        hours = int(value.replace('h', ''))
        total_minutes += hours * 60
    elif 'm' in value:
        # Если значение содержит символ m, то это минуты
        minutes = int(value.replace('m', ''))
        total_minutes += minutes
    elif 's' in value:
        # Если значение содержит символ s, то это секунды
        seconds = int(value.replace('s', ''))
        if seconds % 60 == 0:
            minutes = seconds // 60
            total_minutes += minutes
        else:
            raise ValueError(f"Некорректное количество секунд: {seconds}")

# Выводим общее количество минут
print(f"Общее количество минут: {total_minutes}")
