import pandas as pd

df = pd.read_csv("times.csv")

print("Dados extraídos:")
print(df)


def gerar_mensagem(nome, estado, cidade):
    return (
        f"O time {nome} é do estado de {estado}, "
        f"com sede na cidade de {cidade}."
    )


df["mensagem"] = df.apply(
    lambda linha: gerar_mensagem(
        linha["nome"],
        linha["estado"],
        linha["cidade"]
    ),
    axis=1
)

print("\nDados transformados:")
print(df)


df.to_csv("mensagens_times.csv", index=False)

print("\nArquivo 'mensagens_times.csv' criado com sucesso!")
