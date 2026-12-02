# Calculadora Simples em Python

Calculadora de terminal escrita em Python 3, sem dependências externas.
Ela faz soma, subtração, multiplicação, divisão, potência e resto da divisão.

```
========================================
        CALCULADORA SIMPLES
========================================
   +  Soma
   -  Subtração
   *  Multiplicação
   /  Divisão
  **  Potência
   %  Resto da divisão
Digite 'sair' para encerrar.

Primeiro número: 10
Operação (+, -, *, /, **, %): +
Segundo número: 5
  Resultado: 10 + 5 = 15
```

## Arquivos do repositório

| Arquivo          | Descrição                                              |
|------------------|--------------------------------------------------------|
| `calculadora.py` | Código-fonte da calculadora em Python.                 |
| `calculadora.sh` | Script executável que inicia a calculadora no terminal. |
| `README.md`      | Esta documentação.                                     |

## Requisitos

- **Python 3.6 ou superior**. Para conferir, rode `python3 --version`.
- Um terminal **Bash** para usar o `.sh`: Linux e macOS já têm. No Windows, use o
  **Git Bash** ou o **WSL** (ou rode direto `python calculadora.py`).

---

## Como executar o arquivo `.sh`

### 1. Baixe o repositório

Com Git:

```bash
git clone https://github.com/gabrielcostagb/calculadora-python.git
cd calculadora-python
```

Ou clique em **Code → Download ZIP** no GitHub, extraia o arquivo e abra um
terminal dentro da pasta extraída.

### 2. Dê permissão de execução (só na primeira vez)

```bash
chmod +x calculadora.sh
```

> Se você clonou com Git, a permissão normalmente já vem configurada. O passo é
> necessário principalmente quando o projeto é baixado como ZIP.

### 3. Execute

```bash
./calculadora.sh
```

O `./` indica ao terminal que o script está na pasta atual.

### 4. Use a calculadora

1. Digite o primeiro número e pressione **Enter**.
2. Digite a operação (`+`, `-`, `*`, `/`, `**` ou `%`) e pressione **Enter**.
3. Digite o segundo número e pressione **Enter**.
4. O resultado aparece e a calculadora pede uma nova conta.

Para sair, digite `sair` (ou `q`) em qualquer pergunta, ou pressione **Ctrl+C**.

### Alternativas

Se preferir não usar o `.sh`, rode o Python diretamente:

```bash
python3 calculadora.py
```

Ou execute o `.sh` sem dar permissão de execução:

```bash
bash calculadora.sh
```

### Problemas comuns

| Mensagem                                   | Causa e solução |
|--------------------------------------------|-----------------|
| `Permission denied`                        | Falta permissão de execução. Rode `chmod +x calculadora.sh`. |
| `Erro: Python 3 não encontrado`            | Instale o Python 3 em <https://www.python.org/downloads/>. |
| `bad interpreter: /usr/bin/env: bash^M`    | O arquivo ganhou quebras de linha do Windows. Rode `sed -i 's/\r$//' calculadora.sh`. |
| `No such file or directory`                | Você não está na pasta do projeto. Use `cd calculadora-python`. |

### O que o `calculadora.sh` faz

```bash
#!/usr/bin/env bash
```
A primeira linha (*shebang*) diz ao sistema para executar o arquivo com o Bash.

```bash
set -e
```
Encerra o script imediatamente se algum comando falhar.

```bash
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
```
Descobre a pasta onde o script está. Assim ele encontra o `calculadora.py`
mesmo que você o execute de outro diretório (por exemplo, `~/calculadora-python/calculadora.sh`).

```bash
if command -v python3 ...; then PYTHON=python3
elif command -v python ...; then PYTHON=python
else echo "Erro: ..."; exit 1; fi
```
Procura um Python 3 instalado. Tenta primeiro `python3`; se não existir, usa
`python`, desde que seja versão 3. Se nenhum for encontrado, mostra uma
mensagem de erro.

```bash
exec "$PYTHON" "$DIR/calculadora.py" "$@"
```
Substitui o processo do script pelo Python rodando a calculadora, repassando
quaisquer argumentos recebidos.

---

## Explicação do código Python (`calculadora.py`)

O programa está organizado em quatro partes: as funções de cálculo, a tabela
de operações, as funções de leitura de dados e o laço principal.

### 1. Funções de cálculo

```python
def somar(a, b):
    return a + b

def dividir(a, b):
    if b == 0:
        raise ZeroDivisionError("Não é possível dividir por zero.")
    return a / b
```

Cada operação é uma função pequena que recebe dois números (`a` e `b`) e
devolve o resultado. São seis: `somar`, `subtrair`, `multiplicar`, `dividir`,
`potencia` e `resto`.

`dividir` e `resto` verificam se o divisor é zero e, nesse caso, **lançam** uma
exceção `ZeroDivisionError` com uma mensagem em português. Quem chamou a
função decide o que fazer com o erro (veja o item 4).

### 2. Tabela de operações

```python
OPERACOES = {
    "+": ("Soma", somar),
    "-": ("Subtração", subtrair),
    "*": ("Multiplicação", multiplicar),
    "/": ("Divisão", dividir),
    "**": ("Potência", potencia),
    "%": ("Resto da divisão", resto),
}
```

Um **dicionário** liga cada símbolo digitado pelo usuário a uma tupla com o
nome da operação e a função que a executa. Em Python, funções podem ser
guardadas em variáveis como qualquer outro valor, por isso `somar` aparece sem
parênteses: guardamos a função, sem chamá-la.

Com isso o programa não precisa de uma sequência de `if op == "+" ... elif op == "-" ...`.
Basta buscar `OPERACOES[op]`. Para **adicionar uma operação nova**, escreva a
função e acrescente uma linha ao dicionário. O menu exibido ao iniciar é gerado
a partir dele, então se atualiza sozinho.

### 3. Leitura e validação da entrada

```python
class Sair(Exception):
    """Sinaliza que o usuário pediu para encerrar."""
```
Uma exceção própria usada só para indicar que o usuário quer sair.

```python
def ler_entrada(mensagem):
    texto = input(mensagem).strip()
    if texto.lower() in ("sair", "q", "exit"):
        raise Sair
    return texto
```
Lê uma linha do teclado e remove espaços extras (`strip`). Se o usuário digitou
`sair`, `q` ou `exit`, lança `Sair`. Como todas as perguntas passam por esta
função, dá para sair em qualquer momento.

```python
def ler_numero(mensagem):
    while True:
        texto = ler_entrada(mensagem).replace(",", ".")
        try:
            return float(texto)
        except ValueError:
            print("  Valor inválido. Digite um número (ex.: 10 ou 3,5).")
```
Pede um número até receber um válido. A vírgula é trocada por ponto para aceitar
o formato brasileiro (`3,5`). `float()` converte o texto em número; se o texto
não for numérico, ele lança `ValueError`, que o `except` captura para mostrar um
aviso e repetir a pergunta.

```python
def ler_operacao():
    while True:
        op = ler_entrada("Operação (+, -, *, /, **, %): ")
        if op in OPERACOES:
            return op
        print("  Operação inválida. Escolha uma das opções listadas.")
```
Mesma lógica: repete até o símbolo digitado existir no dicionário `OPERACOES`.

```python
def formatar(numero):
    if numero == int(numero):
        return str(int(numero))
    return f"{numero:.10g}".replace(".", ",")
```
Deixa o resultado mais legível. Números inteiros aparecem sem `.0` (`15` em vez
de `15.0`). Decimais são limitados a 10 algarismos significativos (o formato
`.10g` evita resultados como `0.30000000000000004`) e usam vírgula.

### 4. Laço principal

```python
def main():
    # ... imprime o cabeçalho e o menu ...
    try:
        while True:
            a = ler_numero("Primeiro número: ")
            op = ler_operacao()
            b = ler_numero("Segundo número: ")

            nome, funcao = OPERACOES[op]
            try:
                resultado = funcao(a, b)
                print(f"  Resultado: ... = {formatar(resultado)}\n")
            except ZeroDivisionError as erro:
                print(f"  Erro: {erro}\n")
            except OverflowError:
                print("  Erro: resultado grande demais para ser calculado.\n")
    except (Sair, KeyboardInterrupt, EOFError):
        print("\nAté logo!")
```

1. Exibe o cabeçalho e monta o menu percorrendo `OPERACOES`.
2. Entra em um laço infinito (`while True`) que lê os dois números e a operação.
3. Busca a função no dicionário e a executa com `funcao(a, b)`.
4. O `try/except` interno trata erros de **uma conta**: divisão por zero ou um
   resultado grande demais (por exemplo, `10 ** 1000`). A mensagem aparece e o
   laço continua, sem fechar o programa.
5. O `try/except` externo trata o **encerramento**: `Sair` (o usuário digitou
   `sair`), `KeyboardInterrupt` (Ctrl+C) e `EOFError` (fim da entrada, como
   Ctrl+D). Em todos os casos o programa se despede de forma limpa, sem mostrar
   mensagens de erro do Python.

```python
if __name__ == "__main__":
    main()
```
Faz `main()` rodar apenas quando o arquivo é executado diretamente. Se outro
programa fizer `import calculadora` para reaproveitar as funções (por exemplo,
`calculadora.somar(2, 3)`), a calculadora interativa não é iniciada.

---

## Licença

Uso livre para fins de estudo.
