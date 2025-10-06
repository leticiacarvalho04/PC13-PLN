// Exemplos de texto
const texto = `
O número do pedido é 12345.
O e-mail do cliente é exemplo@dominio.com.
O CEP é 04567-890 e o telefone é (11) 99876-5432.
Ele comprou 3 produtos por R$ 150,00 cada.
A entrega será feita em 05/10/2025.
`;

console.log("==== EXEMPLOS DE REGEX EM JAVASCRIPT ====\n");

// 1. Encontrar números inteiros
const numeros = texto.match(/\d+/g);
console.log("1️⃣ Números encontrados:", numeros);

// 2. Encontrar e-mails
const emails = texto.match(/[\w.-]+@[\w.-]+\.\w+/g);
console.log("2️⃣ E-mails encontrados:", emails);

// 3. Encontrar CEP
const ceps = texto.match(/\d{5}-\d{3}/g);
console.log("3️⃣ CEPs encontrados:", ceps);

// 4. Encontrar telefones
const telefones = texto.match(/\(\d{2}\)\s?\d{4,5}-\d{4}/g);
console.log("4️⃣ Telefones encontrados:", telefones);

// 5. Tokenização por sentenças
const sentencas = texto.trim().split(/[.!?]\s+/);
console.log("5️⃣ Tokenização por sentenças:", sentencas);

// Metacaracteres adicionais (^, $, \s, \S, \w, \b)
console.log("\n==== EXEMPLOS ADICIONAIS ====");

// 6. Linhas que começam com "O"
const inicio = texto.match(/^O/gm);
console.log("6️⃣ Linhas começando com 'O':", inicio);

// 7. Palavras que terminam com ponto
const fim = texto.match(/\w+\.$/gm);
console.log("7️⃣ Palavras terminando com ponto:", fim);

// 8. Valores monetários (R$)
const valores = texto.match(/R\$\s?\d+,\d{2}/g);
console.log("8️⃣ Valores monetários:", valores);

// 9. Palavras longas
const palavrasLongas = texto.match(/\b\w{5,}\b/g);
console.log("9️⃣ Palavras longas:", palavrasLongas);

// 10. Datas
const datas = texto.match(/\d{2}\/\d{2}\/\d{4}/g);
console.log("🔟 Datas encontradas:", datas);
