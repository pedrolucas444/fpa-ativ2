# Projeto Algoritmo de Seleção Simultânea do Maior e do Menor Elementos (MaxMin Select) 

## Descrição do Projeto
o Projeto MaxMin Select tem como intuito implementar o algoritmo MaxMin Select em python, que encontra ao mesmo tempo o maior e o menor valor em uma sequência de números(técnica de divisão e conquista).
Com essa abordagem, busca-se mostrar que é possível diminuir o número de comparações em relação ao método simples (que verifica elemento por elemento), mantendo ainda uma complexidade linear O(n).


### Algoritmo MaxMin Select (divisão e conquista)
1.	Casos-base
- Se a sublista tem 1 elemento, esse elemento é ao mesmo tempo mínimo e máximo.
- Se a sublista tem 2 elementos, compare-os uma vez e retorne (min, max).
2.	Dividir
- Para sublistas maiores, divida o intervalo em duas metades (esquerda e direita).
3.	Conquistar (recursão)
- Calcule recursivamente o (min, max) da metade esquerda e o (min, max) da metade direita.
4.	Combinar
- O mínimo total é min(min_esq, min_dir) e o máximo total é max(max_esq, max_dir).
- Cada combinação usa 2 comparações (uma para o min, outra para o max).
5.	Complexidade e comparações
- Tempo: O(n).
- Número de comparações: para n = 2^k, obtemos T(n) = \frac{3n}{2} - 2 comparações (melhor que o método ingênuo 2n-2).


### Código Implementado(Explicação Linha por Linha)
O código está implementado no arquivo `main.py` e segue a estrutura:

```python
def maxmin_select(valores, left, right):
    # Caso base 1:
    # Se a sublista tem apenas 1 elemento, 
    # ele é ao mesmo tempo o mínimo e o máximo.
    if left == right: 
        return valores[left], valores[left]
    
    # Caso base 2:
    # Se a sublista tem exatamente 2 elementos, 
    # faz uma única comparação para descobrir o menor e o maior.
    if right - left == 1: 
        if valores[left] < valores[right]:
            return valores[left], valores[right]
        else:
            return valores[right], valores[left]
    
    # Passo 1: Dividir
    # Calcula o índice do meio para separar em duas metades
    mid = (left + right) // 2 
    
    # Passo 2: Conquistar (recursão)
    # Aplica a função na metade esquerda
    min1, max1 = maxmin_select(valores, left, mid) 
    # Aplica a função na metade direita
    min2, max2 = maxmin_select(valores, mid + 1, right)
    
    # Passo 3: Combinar
    # O mínimo final é o menor entre os mínimos das duas metades
    # O máximo final é o maior entre os máximos das duas metades
    return min(min1, min2), max(max1, max2)  

if __name__ == "__main__":
    # Lista de exemplo
    valores = [15, 3, 27, 10, 42, 8, 19, 33]
    # Chamada inicial do algoritmo cobrindo toda a lista
    minimo, maximo = maxmin_select(valores, 0, len(valores) - 1)
    # Impressão do resultado final
    print(f"min: {minimo}, max: {maximo}")
```

## Como Executar o Projeto

### Requisitos
- Python 3.x 

### Passos para execução
1. Clone este repositório:
   
   git clone <URL_DO_REPOSITORIO>
   
2. Acesse a pasta do projeto:
   
   cd <NOME_DA_PASTA>
   
3. Execute o código:
   
   python main.py
   

## Relarório Técnico(Complexidade Assintótica)

### Contagem de operações
O algoritmo divide a lista ao meio a cada passo:
- Para n elementos, são gerados dois subproblemas de tamanho n/2.
- Cada chamada recursiva combina os resultados usando 2 comparações: uma para o mínimo e outra para o máximo.
- Nos casos-base:
1. Lista com 1 elemento → 0 comparações
2. Lista com 2 elementos → 1 comparação

O número total de comparações é aproximadamente:
```
T(n) ≈ 3n/2 - 2
```
Portanto, o algoritmo realiza menos comparações que o método ingênuo (2n - 2), mantendo a complexidade linear O(n).


### Teorema mestre
A recorrência que descreve o algoritmo é:
```
T(n) = 2T(n/2) + O(1)
```
- a = 2 (número de subproblemas)
- b = 2 (fator de redução do problema)
- f(n) = O(1) (comparações da combinação)

Calculando:
```
log_b a = log_2 2 = 1
```

- a = 2, b = 2
- c = log_b(a) = log₂(2) = 1
- f(n) = O(1) = O(n⁰)

Comparação:
- f(n) = O(n⁰)
- k = 0 (expoente de f(n))
- c = 1
- Como k = 0 < c = 1

Pelo Caso 1 do Teorema Mestre:
Se f(n) = O(nᵏ) onde k < c, então T(n) = Θ(nᶜ) = Θ(n¹) = Θ(n)

## Diagrama de Visualização
No diagrama abaixo é possível entender a lógica de dividir e conquistar do algoritmo de forma mais clara.

![Exemplo de imagem](assets/15.jpg)

## Conclusão
O algoritmo de divisão e conquista para encontrar o maior e o menor elemento em um vetor mantém complexidade linear O(n), assim como a abordagem iterativa tradicional. Embora não reduza a ordem de complexidade, a solução ilustra de forma elegante a aplicação do paradigma de divisão e conquista. A análise via teorema mestre confirma que a recorrência ```T(n) = 2T(n/2) + O(1)``` resulta em Θ(n), mostrando que o algoritmo é assintoticamente ótimo para esse problema, sendo eficiente mesmo para entradas grandes.