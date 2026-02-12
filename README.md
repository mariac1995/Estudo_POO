# Estudos de Programação Orientada a Objetos (POO) em Python

Este repositório contém um script Python simples para demonstrar conceitos básicos de Programação Orientada a Objetos (POO) utilizando dataclasses.

## Descrição

O script `estudos_poo.py` cria uma classe `Fruta` usando o decorador `@dataclass` do Python. Ele permite ao usuário adicionar frutas a uma lista através de entrada interativa no terminal.

## Funcionalidades

- Definição de uma classe `Fruta` com atributo `nome`
- Criação de instâncias da classe
- Adição de objetos à uma lista
- Iteração sobre a lista para exibir os nomes das frutas usando representação personalizada

## Como Executar

1. Certifique-se de ter Python 3.x instalado.
2. Execute o script no terminal:
   ```
   python estudos_poo.py
   ```
3. Digite o nome de uma fruta ou "sair" para terminar.
4. O script exibirá todas as frutas adicionadas.

## Conceitos Demonstrados

- Classes e objetos
- Atributos de instância
- Uso de dataclasses para simplificar a definição de classes
- Sobrescrita de métodos especiais (como `__str__`)
- Listas para armazenar objetos
- Loops para iterar sobre coleções
- Entrada de usuário via `input()`

## Estrutura do Código

- **Classe Fruta**: Representa uma fruta com um nome.
- **Lista de frutas**: Armazena instâncias da classe Fruta.
- **Loop principal**: Permite adicionar frutas até o usuário digitar "sair".
- **Exibição**: Mostra todas as frutas adicionadas.

## Requisitos

- Python 3.7 ou superior (para suporte a dataclasses)

## Melhorias Possíveis

- Adicionar métodos à classe Fruta
- Implementar validação de entrada
- Salvar/carregar dados de um arquivo
- Criar uma interface gráfica

## Licença

Este projeto é para fins educacionais e está sob a licença MIT.
