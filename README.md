<div align="center">

# 📚 Biblioteca Prata

**Uma biblioteca pessoal no terminal, para guardar os livros que quero comprar e os que já li.**

![Python](https://img.shields.io/badge/PYTHON-3776AB?style=for-the-badge&logo=python&logoColor=white)

</div>

## 💡 Sobre o projeto

Criei este projeto para **treinar e relembrar as estruturas do Python**, como funções, laços de repetição, listas e dicionários, aplicando tudo em algo que faz sentido para mim.

É um projeto de estudo e ainda está em evolução.

## ✨ Funcionalidades

O programa trabalha com duas listas: a **Wish List** (livros que quero comprar) e a de **Livros Lidos**. Cada livro tem título, autor e categoria.

| Opção | O que faz |
|:---:|---|
| `1` | Cadastra um novo livro em uma das listas |
| `2` | Remove um livro pelo título, sem diferenciar maiúsculas de minúsculas |
| `3` | Mostra os livros de uma lista em formato de tabela |
| `4` | Encerra o programa |

## 🧠 O que pratiquei

| Conceito | Onde aparece |
|---|---|
| Funções | Cada ação do menu tem a sua própria função |
| Laço de repetição `for` | Percorrer as listas para exibir e remover livros |
| `enumerate` | Descobrir a posição do livro a ser removido |
| Listas e dicionários | Cada lista guarda vários livros, e cada livro é um dicionário |
| Condicionais `if` / `elif` / `else` | Navegação pelos menus |
| Tratamento de erros `try` / `except` | Entradas inválidas |
| f-strings e métodos de string | Formatação da tabela com `ljust` e `upper` |
| Módulos `os` e `time` | Limpar a tela e pausar entre as ações |
| `if __name__ == '__main__'` | Ponto de entrada do programa |

## ▶️ Como executar

Você precisa do **Python 3.12 ou superior**. Não há bibliotecas externas para instalar.

```bash
python main.py
```

O programa foi feito para o terminal do **Windows**, pois usa o comando `cls` para limpar a tela.

> Por enquanto os dados ficam apenas na memória: ao fechar o programa, as alterações são perdidas.

## 🚀 Próximos passos

- [ ] Adicionar um **banco de dados**, para os livros ficarem salvos
- [ ] Criar uma **interface (front-end)**, para usar a biblioteca fora do terminal

## 👨‍💻 Autor

**Pedro Prata**, estudante de Ciência da Computação na UFF.

[![GitHub](https://img.shields.io/badge/GITHUB-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/OpedroPrataDEV)
[![LinkedIn](https://img.shields.io/badge/LINKEDIN-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/pedro-prata-3674a9289/)
