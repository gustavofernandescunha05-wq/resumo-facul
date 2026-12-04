"""Mostra médias e prazos a partir de uma planilha CSV."""
import argparse
import csv
from collections import defaultdict
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation
from pathlib import Path

COLUNAS = {"disciplina", "atividade", "nota", "prazo", "entregue"}


def gerar_resumo(caminho, hoje):
    notas = defaultdict(list)
    pendencias = []

    with caminho.open(encoding="utf-8-sig", newline="") as arquivo:
        cabecalho = arquivo.readline()
        arquivo.seek(0)
        separador = ";" if ";" in cabecalho else ","
        planilha = csv.DictReader(arquivo, delimiter=separador, strict=True)
        if set(planilha.fieldnames or []) != COLUNAS:
            raise ValueError("Use as colunas disciplina, atividade, nota, prazo e entregue.")

        for linha in planilha:
            try:
                if None in linha or any(valor is None for valor in linha.values()):
                    raise ValueError("quantidade de colunas diferente do cabeçalho")
                disciplina, atividade, nota, prazo, entregue = (
                    linha[campo].strip()
                    for campo in ("disciplina", "atividade", "nota", "prazo", "entregue")
                )
                if not disciplina or not atividade:
                    raise ValueError("preencha disciplina e atividade")
                if entregue.lower() not in {"sim", "não", "nao"}:
                    raise ValueError("em entregue, escreva sim ou não")
                if nota:
                    valor = Decimal(nota.replace(",", "."))
                    if not valor.is_finite() or valor < 0:
                        raise ValueError("a nota precisa ser um número finito e não negativo")
                    notas[disciplina].append(valor)
                else:
                    notas.setdefault(disciplina, [])
                vencimento = date.fromisoformat(prazo) if prazo else None
                if entregue.lower() != "sim":
                    pendencias.append((vencimento, disciplina, atividade))
            except (ValueError, InvalidOperation) as erro:
                detalhe = "nota inválida" if isinstance(erro, InvalidOperation) else str(erro)
                raise ValueError(f"Linha {planilha.line_num}: {detalhe}.") from erro

    resumo = ["Médias por disciplina"]
    for disciplina, valores in sorted(notas.items()):
        media = f"{sum(valores) / len(valores):.2f}".replace(".", ",") if valores else "sem notas"
        resumo.append(f"  {disciplina}: {media}")
    if not notas:
        resumo.append("  Nenhuma atividade cadastrada.")

    resumo.append("\nEntregas pendentes")
    for prazo, disciplina, atividade in sorted(pendencias, key=lambda item: (item[0] is None, item[0] or date.max)):
        if prazo is None:
            aviso = "sem prazo"
        elif prazo < hoje:
            aviso = f"atrasada desde {prazo:%d/%m/%Y}"
        elif prazo == hoje:
            aviso = "vence hoje"
        elif prazo - hoje <= timedelta(days=7):
            aviso = f"vence em breve ({prazo:%d/%m/%Y})"
        else:
            aviso = f"prazo em {prazo:%d/%m/%Y}"
        resumo.append(f"  {disciplina} — {atividade}: {aviso}")
    if not pendencias:
        resumo.append("  Nenhuma entrega pendente.")
    return "\n".join(resumo)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("planilha", type=Path, help="caminho do arquivo CSV")
    args = parser.parse_args()
    try:
        print(gerar_resumo(args.planilha, date.today()))
    except (OSError, ValueError, csv.Error) as erro:
        parser.exit(2, f"Erro: {erro}\n")
