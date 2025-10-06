import nltk
from spellchecker import SpellChecker

# Baixar corpus Mac-Morpho
nltk.download("mac_morpho")
from nltk.corpus import mac_morpho

# Criar conjunto de palavras corretas a partir do corpus
mac_words = set(mac_morpho.words())

# Inicializar SpellChecker
spell = SpellChecker(language='pt')

# Palavras com erros (mínimo 50)
# Contextos: técnico, culinária, cotidiano, etc.
test_words = [
    "computado", "algorítimo", "desenvolvimemto", "aplicaçao", "funcionamnto",
    "processadore", "conecxão", "requizição", "repositório", "inteface",
    "tabelaa", "colunaas", "receit", "ingredientees", "fornoo",
    "acucár", "farinhaa", "batedeira", "misturee", "colherr",
    "amizad", "felicida", "trabalhoo", "pessoa", "comunicaçao",
    "aprendisado", "educaçao", "escolaa", "professsor", "universidaade",
    "computaçao", "logicaa", "estrurura", "dadoss", "programaçaoo",
    "tecnollogia", "inteligenciaa", "artifical", "correçao", "ortograafica",
    "linguagemm", "portuges", "anallise", "dadoos", "estatistca",
    "modeloo", "treinamentoo", "prediçao", "acuraciia", "erroo"
]

# Resultados
total = len(test_words)
correct_mac = 0
correct_spell = 0

print("=== RESULTADOS COMPARATIVOS ===\n")
for w in test_words:
    # Verifica se existe no corpus
    mac_ok = w in mac_words

    # Correção via SpellChecker
    corrected = spell.correction(w)
    spell_ok = corrected in mac_words

    print(f"Palavra: {w:<15} | SpellChecker → {corrected:<15} | No Mac-Morpho: {'Sim' if mac_ok else 'Não'}")

    if mac_ok:
        correct_mac += 1
    if spell_ok:
        correct_spell += 1

print("\n=== RESUMO ===")
print(f"Total de palavras testadas: {total}")
print(f"Corretas segundo Mac-Morpho: {correct_mac}")
print(f"Corretas segundo SpellChecker: {correct_spell}")
print(f"Acurácia SpellChecker (base Mac-Morpho): {correct_spell / total:.2%}")
