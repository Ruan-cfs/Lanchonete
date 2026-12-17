import os
from cardapio import *
from pedidos import *

LARANJA = "\033[38;5;208m"
VERDE = "\033[92m"
VERMELHO = "\033[91m"
AMARELO = "\033[93m"
CIANO = "\033[96m"
BRANCO = "\033[97m"
CINZA = "\033[90m"
NEGRITO = "\033[1m"
RESET = "\033[0m"

LARGURA_CAIXA = 62


def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")
    os.system("")


def imprimir_cabecalho():
    titulo = "SIMULADOR DE PEDIDOS E CAIXA".center(LARGURA_CAIXA)
    subtitulo = "Cardapio, Comandas e Fechamento".center(LARGURA_CAIXA)
    print(f"{LARANJA}╔{'═' * LARGURA_CAIXA}╗{RESET}")
    print(f"{LARANJA}║{NEGRITO}{BRANCO}{titulo}{RESET}{LARANJA}║{RESET}")
    print(f"{LARANJA}║{CINZA}{subtitulo}{RESET}{LARANJA}║{RESET}")
    print(f"{LARANJA}╚{'═' * LARGURA_CAIXA}╝{RESET}")


def linha_secao(titulo):
    texto = f" {titulo} "
    restante = LARGURA_CAIXA - len(texto)
    esq = restante // 2
    dir_ = restante - esq
    return f"{LARANJA}├{'─' * esq}{NEGRITO}{CIANO}{texto}{RESET}{LARANJA}{'─' * dir_}┤{RESET}"


def item_menu(codigo, descricao):
    return (
        f"{LARANJA}│{RESET}  "
        f"{NEGRITO}{LARANJA}{codigo:<3}{RESET}"
        f"{CINZA}-{RESET} "
        f"{BRANCO}{descricao:<53}{RESET}"
        f"{LARANJA}  │{RESET}"
    )


def imprimir_menu():
    print(f"\n{LARANJA}┌{'─' * LARGURA_CAIXA}┐{RESET}")
    print(linha_secao("CARDAPIO"))
    print(item_menu("1", "Ver cardapio completo"))
    print(item_menu("2", "Ver itens de uma categoria"))
    print(item_menu("3", "Adicionar novo item / categoria"))

    print(linha_secao("PEDIDOS"))
    print(item_menu("4", "Iniciar novo pedido"))
    print(item_menu("5", "Ver pedido atual"))
    print(item_menu("6", "Finalizar pedido e lancar no caixa"))
    print(item_menu("7", "Cancelar pedido atual"))

    print(linha_secao("CAIXA"))
    print(item_menu("8", "Ver resumo do caixa e historico"))

    print(linha_secao("SISTEMA"))
    print(item_menu("0", "Sair"))
    print(f"{LARANJA}└{'─' * LARGURA_CAIXA}┘{RESET}")


def mostrar_aviso(texto, tipo="info"):
    if tipo == "erro":
        cor = VERMELHO
        rotulo = " ERRO "
    elif tipo == "sucesso":
        cor = VERDE
        rotulo = " OK "
    elif tipo == "alerta":
        cor = AMARELO
        rotulo = " ATENCAO "
    else:
        cor = CIANO
        rotulo = " INFO "

    borda = f"{cor}{'─' * (LARGURA_CAIXA - len(rotulo))}"
    print(f"\n{cor}┌{rotulo}{borda}┐{RESET}")
    for linha in texto.split("\n"):
        print(f"{cor}│{RESET} {BRANCO}{linha}{RESET}")
    print(f"{cor}└{'─' * LARGURA_CAIXA}┘{RESET}")


def exibir_cardapio_formatado(catalogo, categoria_filtro=None):
    if not catalogo:
        mostrar_aviso("O cardapio esta vazio no momento.", "alerta")
        return

    categorias = [categoria_filtro] if categoria_filtro else list(catalogo.keys())

    for cat in categorias:
        itens = catalogo.get(cat, [])
        titulo_cat = f" {cat.upper()} "
        print(f"\n{LARANJA}┌{titulo_cat}{'─' * max(0, LARGURA_CAIXA - len(titulo_cat))}┐{RESET}")

        if not itens:
            print(f"{LARANJA}│{RESET} {CINZA}(Nenhum item cadastrado nesta categoria){RESET}")
        else:
            for idx, item in enumerate(itens, start=1):
                nome = item["nome"]
                preco_str = f"R$ {item['preco']:6.2f}"
                linha = f"  {idx:>2}. {nome:<42} {VERDE}{preco_str}{RESET}"
                print(f"{LARANJA}│{RESET}{linha}")

        print(f"{LARANJA}└{'─' * LARGURA_CAIXA}┘{RESET}")


def exibir_resumo_pedido(pedido_atual):
    if not pedido_atual:
        mostrar_aviso("Nenhum pedido em aberto no momento.", "alerta")
        return

    print(f"\n{LARANJA}┌{' COMANDA ATUAL '}{'─' * (LARGURA_CAIXA - 15)}┐{RESET}")
    total = 0.0
    for item in pedido_atual:
        subtotal = item["preco"] * item["quantidade"]
        total += subtotal
        desc = f"{item['quantidade']}x {item['nome']}"
        val = f"R$ {subtotal:6.2f}"
        print(f"{LARANJA}│{RESET}  {BRANCO}{desc:<44}{RESET} {VERDE}{val}{RESET}")
    print(f"{LARANJA}├{'─' * LARGURA_CAIXA}┤{RESET}")
    total_str = f"R$ {total:6.2f}"
    print(f"{LARANJA}│{RESET}  {NEGRITO}{LARANJA}{'TOTAL DO PEDIDO':<44}{RESET} {NEGRITO}{VERDE}{total_str}{RESET}")
    print(f"{LARANJA}└{'─' * LARGURA_CAIXA}┘{RESET}")


def main():
    pedido_atual = []
    historico_pedidos = []

    while True:
        limpar_tela()
        imprimir_cabecalho()

        status_pedido = f"{len(pedido_atual)} item(ns) no pedido atual" if pedido_atual else "Nenhum pedido aberto"
        total_caixa = sum(p.get("total", 0.0) for p in historico_pedidos)
        print(f"{CINZA}Status: {BRANCO}{status_pedido}{CINZA}  |  Caixa: {VERDE}R$ {total_caixa:.2f}{RESET}")

        imprimir_menu()
        opcao = input(f"\n{NEGRITO}{LARANJA}Escolha uma opcao:{RESET} ").strip()

        if opcao == "1":
            exibir_cardapio_formatado(cardapio)

        elif opcao == "2":
            categorias = list(cardapio.keys())
            print(f"\n{CIANO}Categorias disponiveis:{RESET}")
            for i, cat in enumerate(categorias, start=1):
                print(f"  {LARANJA}{i}.{RESET} {cat}")
            escolha = input("\nDigite o numero ou nome da categoria: ").strip().lower()
            if escolha.isdigit() and 1 <= int(escolha) <= len(categorias):
                exibir_cardapio_formatado(cardapio, categorias[int(escolha) - 1])
            elif escolha in cardapio:
                exibir_cardapio_formatado(cardapio, escolha)
            else:
                mostrar_aviso("Categoria nao encontrada.", "erro")

        elif opcao == "3":
            print(f"\n{CIANO}--- AREA ADMINISTRATIVA (CARDAPIO) ---{RESET}")
            senha = input("Digite a senha de admin: ").strip()

            if not verificar_senha_admin(senha):
                mostrar_aviso("Senha incorreta! Acesso negado para alterar o cardapio.", "erro")
            else:
                mostrar_aviso("Acesso liberado!", "sucesso")
                if cardapio:
                    print(f"{CINZA}Categorias existentes: {', '.join(cardapio.keys())}{RESET}")

                cat = input("Categoria: ").strip()
                nome = input("Nome do item: ").strip()
                preco_raw = input("Preco (ex: 18.00): ").strip().replace(",", ".")

                try:
                    preco = float(preco_raw)
                    ok, msg = adicionar_item_cardapio(cardapio, cat, nome, preco)
                    mostrar_aviso(msg, "sucesso" if ok else "erro")
                except ValueError:
                    mostrar_aviso("Digite um numero valido para o preco.", "erro")

        elif opcao == "4":
            if not cardapio:
                mostrar_aviso("Cardapio vazio. Cadastre um item na opcao 3 primeiro.", "alerta")
            else:
                categorias = list(cardapio.keys())
                print(f"\n{CIANO}--- ESCOLHA A CATEGORIA ---{RESET}")
                for i, cat in enumerate(categorias, start=1):
                    qtd_itens = len(cardapio[cat])
                    print(f"  {LARANJA}{i}.{RESET} {cat} {CINZA}({qtd_itens} itens){RESET}")

                escolha_cat = input("\nNumero da categoria: ").strip()
                if not escolha_cat.isdigit() or not (1 <= int(escolha_cat) <= len(categorias)):
                    mostrar_aviso("Categoria invalida.", "erro")
                else:
                    cat_escolhida = categorias[int(escolha_cat) - 1]
                    itens = cardapio[cat_escolhida]

                    if not itens:
                        mostrar_aviso(f"Nao ha itens em '{cat_escolhida}'.", "alerta")
                    else:
                        exibir_cardapio_formatado(cardapio, cat_escolhida)
                        escolha_item = input("Numero do item: ").strip()
                        qtd_raw = input("Quantidade: ").strip()

                        if not escolha_item.isdigit() or not qtd_raw.isdigit():
                            mostrar_aviso("Digite numeros inteiros para o item e a quantidade.", "erro")
                        else:
                            ok, msg = adicionar_ao_pedido(
                                cardapio,
                                pedido_atual,
                                cat_escolhida,
                                int(escolha_item),
                                int(qtd_raw),
                            )
                            mostrar_aviso(msg, "sucesso" if ok else "erro")

        elif opcao == "5":
            exibir_resumo_pedido(pedido_atual)

        elif opcao == "6":
            if not pedido_atual:
                mostrar_aviso("Nao ha itens no pedido atual para finalizar.", "alerta")
            else:
                exibir_resumo_pedido(pedido_atual)
                print(f"\n{CIANO}Formas de pagamento:{RESET}")
                print(f"  {LARANJA}1.{RESET} Dinheiro")
                print(f"  {LARANJA}2.{RESET} Pix")
                print(f"  {LARANJA}3.{RESET} Cartao")

                escolha_pag = input("\nEscolha a forma de pagamento: ").strip()
                mapa_pag = {"1": "dinheiro", "2": "pix", "3": "cartao"}

                if escolha_pag not in mapa_pag:
                    mostrar_aviso("Opcao de pagamento invalida.", "erro")
                else:
                    forma = mapa_pag[escolha_pag]
                    valor_pago = None

                    if forma == "dinheiro":
                        raw = input("Valor recebido em dinheiro (R$): ").strip().replace(",", ".")
                        try:
                            valor_pago = float(raw)
                        except ValueError:
                            mostrar_aviso("Digite um valor numerico valido.", "erro")
                            input(f"\n{CINZA}Pressione ENTER para continuar...{RESET}")
                            continue

                    ok, msg, registro = finalizar_pedido(
                        pedido_atual,
                        historico_pedidos,
                        forma,
                        valor_pago,
                    )

                    if not ok:
                        mostrar_aviso(msg, "erro")
                    else:
                        print(f"\n{VERDE}┌{' COMPROVANTE PEDIDO #' + str(registro['numero']) + ' ':{'─'}<{LARGURA_CAIXA}}┐{RESET}")
                        for item in registro["itens"]:
                            sub = item["preco"] * item["quantidade"]
                            desc = f"{item['quantidade']}x {item['nome']}"
                            val = f"R$ {sub:6.2f}"
                            print(f"{VERDE}│{RESET}  {BRANCO}{desc:<44}{RESET} {VERDE}{val}{RESET}")
                        print(f"{VERDE}├{'─' * LARGURA_CAIXA}┤{RESET}")
                        print(f"{VERDE}│{RESET}  {NEGRITO}{BRANCO}{'TOTAL':<44}{RESET} {NEGRITO}{VERDE}R$ {registro['total']:6.2f}{RESET}")
                        print(f"{VERDE}│{RESET}  {CINZA}{'Pagamento':<44}{RESET} {BRANCO}{registro['forma_pagamento'].capitalize()}{RESET}")
                        if registro["forma_pagamento"] == "dinheiro":
                            print(f"{VERDE}│{RESET}  {CINZA}{'Valor pago':<44}{RESET} {BRANCO}R$ {registro['valor_pago']:6.2f}{RESET}")
                            print(f"{VERDE}│{RESET}  {CINZA}{'Troco':<44}{RESET} {AMARELO}R$ {registro['troco']:6.2f}{RESET}")
                        print(f"{VERDE}└{'─' * LARGURA_CAIXA}┘{RESET}")

        elif opcao == "7":
            if not pedido_atual:
                mostrar_aviso("Ja nao existe pedido aberto para cancelar.", "alerta")
            else:
                pedido_atual.clear()
                mostrar_aviso("Pedido atual cancelado com sucesso.", "sucesso")

        elif opcao == "8":
            if not historico_pedidos:
                mostrar_aviso(f"Caixa zerado ate o momento. Total: R$ {total_caixa:.2f}", "info")
            else:
                mostrar_aviso(f"Pedidos finalizados: {len(historico_pedidos)} | Total em caixa: R$ {total_caixa:.2f}", "sucesso")

        elif opcao == "0":
            print(f"\n{LARANJA}Encerrando o sistema. Ate a proxima!{RESET}")
            break

        else:
            mostrar_aviso("Opcao invalida! Escolha um numero do menu.", "erro")

        input(f"\n{CINZA}Pressione ENTER para continuar...{RESET}")


if __name__ == "__main__":
    main()