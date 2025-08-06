import json

class Contato:
    def __init__(self, id, nome, email, telefone):
        self.set_id(id)
        self.set_nome(nome)
        self.set_email(email)
        self.set_telefone(telefone)

    def set_id(self, id):
        if id < 0:
            raise ValueError("ID inválido")
        self.__id = id
    def get_id(self):
        return self.__id

    def set_nome(self, nome):
        if nome.strip() == "":
            raise ValueError("Nome inválido")
        self.__nome = nome
    def get_nome(self):
        return self.__nome

    def set_email(self, e):
        if e == "": raise ValueError("E-mail não pode ser vazio.")
        self.__email = e
    def get_email(self):
        return self.__email

    def set_telefone(self, telefone):
        if telefone.strip() == "":
            raise ValueError("Telefone inválido")
        self.__telefone = telefone
    def get_telefone(self):
        return self.__telefone

    def to_dict(self):
        return {
            "id": self.get_id(),
            "nome": self.get_nome(),
            "email": self.get_email(),
            "telefone": self.get_telefone()
        }

    @staticmethod
    def from_dict(d):
        return Contato(d["id"], d["nome"], d["email"], d["telefone"])

    def __str__(self):
        return f"ID: {self.__id} - Nome: {self.__nome} - E-mail: {self.__email} Telefone: {self.__telefone}"


class ContatoDAO:
    __contatos = []
    __arquivo = "contatos.json"

    @classmethod
    def __abrir(cls, nome_arq="contatos.json"):
        try:
            with open(nome_arq, mode="r") as arquivo:
                contatos_json = json.load(arquivo)
                lista = []
                for obj in contatos_json:
                    c = Contato.from_dict(obj)   
                    lista.append(c)
                cls.__contatos = lista
        except FileNotFoundError:
            cls.__contatos = []

    @classmethod
    def __salvar(cls, nome_arq="contatos.json"):
        lista = []
        for c in cls.__contatos:
            lista.append(c.to_dict())
        with open(cls.__arquivo, mode="w") as arquivo: 
            with open(nome_arq, mode="w") as arquivo:
                json.dump(lista, arquivo)

    @classmethod
    def inserir(cls, contato):
        cls.__abrir()
        cls.__contatos.append(contato)
        cls.__salvar()

    @classmethod
    def listar(cls):
        cls.__abrir()
        return cls.__contatos

    @classmethod
    def listar_id(cls, id):
        cls.__abrir()
        for c in cls.__contatos:
            if c.get_id() == id:
                return c
        return None

    @classmethod
    def atualizar(cls, contato):
        cls.__abrir()
        for c in cls.__contatos:
            if c.get_id() == contato.get_id():
                c.set_nome(contato.get_nome())
                c.set_email(contato.get_email())
                c.set_telefone(contato.get_telefone())
                cls.__salvar()
                return True
        return False

    @classmethod
    def excluir(cls, id):
        cls.__abrir()
        nova_lista = []
        encontrou = False
        for c in cls.__contatos:
            if c.get_id() != id:
                nova_lista.append(c)
            else:
                encontrou = True
        cls.__contatos = nova_lista
        if encontrou:
            cls.__salvar()
        return encontrou

class ContatoView:
    @staticmethod
    def inserir(id, nome, email, telefone):
        contato = Contato(id, nome, email, telefone)
        ContatoDAO.inserir(contato)

    @staticmethod
    def listar():
        return ContatoDAO.listar()

    @staticmethod
    def listar_id(id):
        return ContatoDAO.listar_id(id)

    @staticmethod
    def atualizar(id, nome, email, telefone):
        contato = Contato(id, nome, email, telefone)
        return ContatoDAO.atualizar(contato)

    @staticmethod
    def excluir(id):
        return ContatoDAO.excluir(id)

class ContatoUI:
    @classmethod
    def main(cls):
        op = 0
        while op != 6:
            op = cls.menu()
            if op == 1: cls.inserir()
            if op == 2: cls.listar()
            if op == 3: cls.listar_id()
            if op == 4: cls.atualizar()
            if op == 5: cls.excluir()

    @classmethod
    def menu(cls):
        print("1-Inserir, 2-Listar, 3-Listar pelo ID, 4-Atualizar, 5-Excluir, 6-Fim")
        return int(input("Informe uma opção: "))


    @classmethod
    def inserir(cls):
        id = int(input("ID: "))
        nome = input("Nome: ")
        email = input("E-mail: ")
        telefone = input("Telefone: ")
        ContatoView.inserir(id, nome, email, telefone)

    @classmethod
    def listar(cls):
        lista = ContatoView.listar()
        if lista:
            for contato in lista:
                print(contato)
        else:
            print("Nenhum contato encontrado.")

    @classmethod
    def listar_id(cls):
        id = int(input("Digite o ID: "))
        contato = ContatoView.listar_id(id)
        if contato:
            print(contato)
        else:
            print("Contato não encontrado.")

    @classmethod
    def atualizar(cls):
        id = int(input("ID do contato a atualizar: "))
        nome = input("Novo nome: ")
        email = input("E-mail: ")
        telefone = input("Novo telefone: ")
        if ContatoView.atualizar(id, nome, email, telefone):
            print("Contato atualizado.")
        else:
            print("Contato não encontrado.")

    @classmethod
    def excluir(cls):
        id = int(input("ID do contato a excluir: "))
        if ContatoView.excluir(id):
            print("Contato excluído.")
        else:
            print("Contato não encontrado.")

ContatoUI.main()