
**main.py**
```python
texto = input('Digite uma palavra ou frase: ').replace(' ', '').lower()
if texto == texto[::-1]:
    print('É palíndromo!')
else:
    print('Não é palíndromo.')