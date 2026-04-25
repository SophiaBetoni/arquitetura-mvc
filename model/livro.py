class Livro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.preco = "Consultar na loja"
        self.disponibilidade = "Disponível para reserva"
        self.reservado = False