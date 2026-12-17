def validar_grupo(texto):
    """Recebe texto. Devolve (tamanho, None) ou (None, mensagem)."""
    texto = texto.strip()
    if not texto:
        return None, "Informe o tamanho do grupo."

    try:
        tamanho = int(texto)
    except ValueError:
        return None, "O tamanho do grupo deve ser um número inteiro."

    if tamanho < 1 or tamanho > 8:
        return None, "O grupo deve ter entre 1 e 8 pessoas."

    return tamanho, None


def filtrar_oficinas(oficinas, tamanho):
    """Recebe uma lista e um inteiro válido. Devolve uma lista de oficinas."""
    return [
        oficina
        for oficina in oficinas
        if oficina["aberta"] is True and oficina["vagas"] >= tamanho
    ]


# 4. Explique uma decisão. Complete os comentários abaixo.
# Trecho que decide a inclusão:
#   A condição no if da compreensão da lista,
#   que exige aberta is True e vagas >= tamanho.
#
# Robótica e Cinema para um grupo de 4 pessoas:
#   Para 4 pessoas, Robótica entra porque está aberta e tem exatamente 4 vagas,
#   Cinema não entra porque está fechada, apesar de ter vagas suficientes.
#
# Se precisasse sobrar uma vaga após acomodar o grupo (regra e resultado):
#   Para sobrar ao menos uma vaga, a regra seria vagas >= tamanho + 1. Para 4,
#   entraria apenas Fotografia: Robótica tem exatamente 4 vagas e Cinema está
#   fechada; Cordel não tem vagas suficientes.
