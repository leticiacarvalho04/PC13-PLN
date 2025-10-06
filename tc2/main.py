import re

# Exemplos de texto
texto = """
O número do pedido é 12345.
O e-mail do cliente é exemplo@dominio.com.
O CEP é 04567-890 e o telefone é (11) 99876-5432.
Ele comprou 3 produtos por R$ 150,00 cada.
A entrega será feita em 05/10/2025.
"""

print("==== EXEMPLOS DE REGEX EM PYTHON ====\n")

# 1. Encontrar números inteiros
numeros = re.findall(r"\d+", texto)
print("1️⃣ Números encontrados:", numeros)

# 2. Encontrar e-mails
emails = re.findall(r"[\w\.-]+@[\w\.-]+\.\w+", texto)
print("2️⃣ E-mails encontrados:", emails)

# 3. Encontrar CEP
ceps = re.findall(r"\d{5}-\d{3}", texto)
print("3️⃣ CEPs encontrados:", ceps)

# 4. Encontrar telefones com DDD
telefones = re.findall(r"\(\d{2}\)\s?\d{4,5}-\d{4}", texto)
print("4️⃣ Telefones encontrados:", telefones)

# 5. Tokenização por sentenças
sentencas = re.split(r"[.!?]\s+", texto.strip())
print("5️⃣ Tokenização por sentenças:", sentencas)

# Metacaracteres adicionais:
# ^ - início, $ - fim, \s - espaço, \S - não-espaço, \w - caractere de palavra, \b - limite
print("\n==== EXEMPLOS ADICIONAIS ====")

# 6. Palavras no início de linha
inicio = re.findall(r"^O", texto, flags=re.MULTILINE)
print("6️⃣ Linhas começando com 'O':", inicio)

# 7. Palavras que terminam com ponto
fim = re.findall(r"\w+\.$", texto, flags=re.MULTILINE)
print("7️⃣ Palavras no fim da linha com ponto:", fim)

# 8. Encontrar valores monetários (R$)
valores = re.findall(r"R\$\s?\d+,\d{2}", texto)
print("8️⃣ Valores monetários:", valores)

# 9. Palavras de pelo menos 5 letras
palavras_longas = re.findall(r"\b\w{5,}\b", texto)
print("9️⃣ Palavras longas:", palavras_longas)

# 10. Datas (dd/mm/aaaa)
datas = re.findall(r"\d{2}/\d{2}/\d{4}", texto)
print("🔟 Datas encontradas:", datas)
