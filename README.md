# Resumo Facul

Script em Python que lê uma planilha CSV e mostra a média simples das notas registradas por disciplina, as entregas pendentes e os prazos. O exemplo usa dados fictícios.

## Como rodar

Extraia o ZIP e abra um terminal na pasta `resumo-facul`. No Windows com Python 3.8 ou superior, rode:

```powershell
py resumo.py exemplo.csv
```

No macOS ou Linux, use `python3 resumo.py exemplo.csv`. O script usa apenas a biblioteca padrão do Python.

## Como montar sua planilha

Use o exemplo como modelo ou salve uma planilha do Excel como CSV UTF-8. Mantenha os nomes das colunas `disciplina`, `atividade`, `nota`, `prazo` e `entregue`. O arquivo pode usar ponto e vírgula ou vírgula como separador.

- Deixe a nota vazia enquanto a atividade estiver sem correção. Zero conta na média. Use a mesma escala para as notas de cada disciplina. A média é simples e pode diferir da média oficial do curso.
- Use datas no formato `AAAA-MM-DD`, ou deixe o prazo em branco. O script considera a data do computador e sinaliza entregas dos próximos sete dias.
- Marque `sim` quando a atividade estiver entregue, mesmo se a nota ainda não saiu. Marque `não` para incluir a atividade nas pendências.
