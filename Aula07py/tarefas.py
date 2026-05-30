class Tarefa:
    tarefas = []

    def __init__(self, titulo, descricao):
        self.titulo = titulo
        self.descricao = descricao
        self.concluido = False
        Tarefa.tarefas.append(self)

    def __str__(self):
        return f'{self.titulo} | {self.descricao}'

    @classmethod
    def mostrarResumo(cls):
        print(f'Quantidade de tarefas: {len(cls.tarefas)}')

        for i, tarefa in enumerate(cls.tarefas, start=1):
            print(f'{i}. {tarefa}')


tarefa_01 = Tarefa('Corrigir Provas', 'Corrigir provas 01')
tarefa_02 = Tarefa('Estudar Python', 'Estudar Orientação a objetos')

Tarefa.mostrarResumo()