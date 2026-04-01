class Tester:

    def __init__(self, name):
        self.name = name  # Используем self для сохранения имени

    def work_hard(self, deadline=True):
        if deadline:
            print(f'{self.name} Что ж, ещё часок поработаю!')
        else:
            print(f'{self.name} Можно отдыхать')

# Пример использования класса
tester_1 = Tester(name='tester_1')
tester_1.work_hard(deadline=False)  # 'tester_1 Можно отдыхать'
tester_2 = Tester(name='tester_2')
tester_2.work_hard(deadline=True)   # 'tester_2 Что ж, ещё часок поработаю!'
