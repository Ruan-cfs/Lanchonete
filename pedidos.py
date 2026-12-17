from cardapio import cardapio

historico_pedidos = []


def mostrar_opcoes_cat(cardapio):
    print("\n--- CATEGORIAS ---")
    categorias = list(cardapio.keys())
    for i, cat in enumerate(categorias, start=1):
        print(f"{i}. {cat}")
    return categorias


def criar_pedido(cardapio):
    pedido_atual = []

    while True:
        categorias = mostrar_opcoes_cat(cardapio)
        escolha_cat = input("\nEscolha o numero da categoria (ou 'fim' para fechar pedido): ").strip().lower()
        if escolha_cat == "fim":
            break

        if not escolha_cat.isdigit() or not (1 <= int(escolha_cat) <= len(categorias)):
            print("Categoria invalida.")
            continue

        cat_selecionada = categorias[int(escolha_cat) - 1]
        itens = cardapio[cat_selecionada]

        print(f"\n--- ITENS DE {cat_selecionada.upper()} ---")
        for i, item in enumerate(itens, start=1):
            print(f"{i}. {item['nome']} - R$ {item['preco']:.2f}")

        escolha_item = input("Escolha o numero do lanche: ").strip()
        if not escolha_item.isdigit() or not (1 <= int(escolha_item) <= len(itens)):
            print("Item invalido.")
            continue

        item_escolhido = itens[int(escolha_item) - 1]

        try:
            qtd = int(input("Quantidade: "))
            if qtd <= 0:
                print("Quantidade deve ser maior que zero.")
                continue
        except ValueError:
            print("Digite um numero valido para a quantidade.")
            continue

        pedido_atual.append({
            "categoria": cat_selecionada,
            "nome": item_escolhido["nome"],
            "preco": item_escolhido["preco"],
            "quantidade": qtd,
        })
        print(f"Adicionado: {qtd}x {item_escolhido['nome']}")

    if not pedido_atual:
        print("Nenhum item adicionado ao pedido.")
        return

    total = sum(p["preco"] * p["quantidade"] for p in pedido_atual)
    print("\n=== TOTAL DO PEDIDO ===")
    for p in pedido_atual:
        print(f"{p['quantidade']}x {p['nome']} -> R$ {p['preco'] * p['quantidade']:.2f}")
    print(f"VALOR FINAL: R$ {total:.2f}")

    historico_pedidos.append({"itens": pedido_atual, "total": total})


def normalizar_texto(texto):
    return " ".join(texto.strip().lower().split())


def adicionar_item_cardapio(catalogo, categoria, nome_item, preco):
    cat = normalizar_texto(categoria)
    nome = " ".join(nome_item.strip().split())

    if not cat or not nome:
        return False, "Categoria e nome do item nao podem ficar vazios."
    if preco <= 0:
        return False, "O preco deve ser maior que zero."

    itens = catalogo.setdefault(cat, [])
    for item in itens:
        if normalizar_texto(item["nome"]) == normalizar_texto(nome):
            return False, f"O item '{item['nome']}' ja existe na categoria '{cat}'."

    preco_limpo = round(float(preco), 2)
    itens.append({"nome": nome, "preco": preco_limpo})
    return True, f"Adicionado '{nome}' em '{cat}' por R$ {preco_limpo:.2f}."


def adicionar_ao_pedido(catalogo, pedido_atual, categoria, indice_item, quantidade):
    if quantidade <= 0:
        return False, "A quantidade deve ser pelo menos 1."

    itens = catalogo.get(categoria, [])
    if not itens:
        return False, f"A categoria '{categoria}' nao possui itens."

    if not (1 <= indice_item <= len(itens)):
        return False, "Numero do item invalido."

    item_escolhido = itens[indice_item - 1]

    # Se o item ja esta no pedido atual, apenas soma a quantidade
    for item_pedido in pedido_atual:
        if (
            normalizar_texto(item_pedido["nome"]) == normalizar_texto(item_escolhido["nome"])
            and item_pedido["preco"] == item_escolhido["preco"]
        ):
            item_pedido["quantidade"] += quantidade
            return True, f"+{quantidade}x '{item_escolhido['nome']}' somado ao pedido atual."

    pedido_atual.append({
        "categoria": categoria,
        "nome": item_escolhido["nome"],
        "preco": item_escolhido["preco"],
        "quantidade": quantidade,
    })
    return True, f"{quantidade}x '{item_escolhido['nome']}' adicionado ao pedido atual."


SENHA_ADMIN = "200118"

def verificar_senha_admin(senha):
    return senha.strip() == SENHA_ADMIN


def finalizar_pedido(pedido_atual, historico_pedidos, forma_pagamento, valor_pago=None):
    if not pedido_atual:
        return False, "Nao ha itens no pedido atual para finalizar.", None

    total = round(sum(item["preco"] * item["quantidade"] for item in pedido_atual), 2)
    forma = forma_pagamento.strip().lower()

    if forma not in ("dinheiro", "pix", "cartao"):
        return False, "Forma de pagamento invalida. Use dinheiro, pix ou cartao.", None

    troco = 0.0
    if forma == "dinheiro":
        if valor_pago is None or valor_pago < total:
            return False, f"Valor pago insuficiente. O total e R$ {total:.2f}.", None
        troco = round(valor_pago - total, 2)
    else:
        valor_pago = total

    registro = {
        "numero": len(historico_pedidos) + 1,
        "itens": [item.copy() for item in pedido_atual],
        "total": total,
        "forma_pagamento": forma,
        "valor_pago": round(float(valor_pago), 2),
        "troco": troco,
    }

    historico_pedidos.append(registro)
    pedido_atual.clear()

    return True, f"Pedido #{registro['numero']} finalizado com sucesso!", registro