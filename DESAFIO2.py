"""
BiblioPy - Sistema de Gerenciamento de Biblioteca (Etapas 1 e 2)
Disciplina: Lógica de Programação - UNIVAP (FEAU)
"""


def limpar_texto(valor: str) -> str:
    """Remove espaços em branco nas extremidades de uma string."""
    return valor.strip()


def ler_inteiro_positivo(mensagem: str, minimo: int = 1) -> int | None:
    """
    Lê e valida um número inteiro >= minimo.
    Retorna None se a entrada for inválida.
    """
    entrada = input(mensagem).strip()
    try:
        numero = int(entrada)
    except ValueError:
        print("Erro: digite um número inteiro válido.")
        return None

    if numero < minimo:
        print(f"Erro: o valor deve ser maior ou igual a {minimo}.")
        return None

    return numero


def buscar_livro(livros: list[dict], codigo: str) -> dict | None:
    """Localiza um livro pelo código utilizando laço de repetição."""
    codigo_alvo = codigo.strip().upper()
    for livro in livros:
        if livro["codigo"] == codigo_alvo:
            return livro
    return None


def buscar_usuario(usuarios: list[dict], codigo: str) -> dict | None:
    """Localiza um usuário pelo código utilizando laço de repetição."""
    codigo_alvo = codigo.strip().upper()
    for usuario in usuarios:
        if usuario["codigo"] == codigo_alvo:
            return usuario
    return None


def tem_emprestimo_ativo_livro(emprestimos: list[dict], codigo_livro: str) -> bool:
    """Verifica se existe empréstimo ativo para determinado livro."""
    for emp in emprestimos:
        if emp["codigo_livro"] == codigo_livro and emp["ativo"]:
            return True
    return False


def tem_emprestimo_ativo_usuario(emprestimos: list[dict], codigo_usuario: str) -> bool:
    """Verifica se existe empréstimo ativo para determinado usuário."""
    for emp in emprestimos:
        if emp["codigo_usuario"] == codigo_usuario and emp["ativo"]:
            return True
    return False


def exibir_menu() -> None:
    """Exibe o menu principal unificado da aplicação (Etapa 2)."""
    print("\nBIBLIOPY")
    print("1 - Cadastrar livro")
    print("2 - Cadastrar usuário")
    print("3 - Listar livros")
    print("4- Listar usuários")
    print("5 - Realizar empréstimo")
    print("6 - Realizar devolução")
    print("7 - Consultar situação de um livro")
    print("8 - Consultar resumo da biblioteca")
    print("9 - Alterar cadastro de livro")
    print("10 - Alterar cadastro de usuário")
    print("11 - Excluir livro")
    print("12 - Excluir usuário")
    print("13 - Visualizar matriz de movimentação")
    print("14- Consultar análise estatística")
    print("15- Consultar ranking de livros")
    print("16- Realizar busca recursiva")
    print("17 - Consultar soma recursiva de empréstimos")
    print("18 - Gerar relatório consolidado")
    print("0 - Encerrar aplicação")


def cadastrar_livro(livros: list[dict]) -> None:
    """Cadastra um novo livro validando código único, campos obrigatórios e exemplares."""
    print("\n--- Cadastro de Livro ---")
    codigo = limpar_texto(input("Código do livro: ")).upper()
    if not codigo:
        print("Erro: o código do livro não pode estar vazio.")
        return

    if buscar_livro(livros, codigo) is not None:
        print("Erro: já existe um livro cadastrado com esse código.")
        return

    titulo = limpar_texto(input("Título da obra: "))
    if not titulo:
        print("Erro: o título não pode estar vazio.")
        return

    autor = limpar_texto(input("Nome do autor: "))
    if not autor:
        print("Erro: o nome do autor deve ser informado.")
        return

    categoria = limpar_texto(input("Categoria da obra: "))
    if not categoria:
        print("Erro: a categoria deve ser informada.")
        return

    total_exemplares = ler_inteiro_positivo("Quantidade total de exemplares: ", minimo=1)
    if total_exemplares is None:
        return

    novo_livro = {
        "codigo": codigo,
        "titulo": titulo,
        "autor": autor,
        "categoria": categoria,
        "total_exemplares": total_exemplares,
        "disponiveis": total_exemplares,
        "total_emprestimos": 0,
    }
    livros.append(novo_livro)
    print(f"Livro '{titulo}' cadastrado com sucesso!")


def cadastrar_usuario(usuarios: list[dict]) -> None:
    """Cadastra um novo usuário validando código único, campos obrigatórios e tipo."""
    print("\n--- Cadastro de Usuário ---")
    codigo = limpar_texto(input("Código do usuário: ")).upper()
    if not codigo:
        print("Erro: o código do usuário não pode estar vazio.")
        return

    if buscar_usuario(usuarios, codigo) is not None:
        print("Erro: já existe um usuário cadastrado com esse código.")
        return

    nome = limpar_texto(input("Nome completo: "))
    if not nome:
        print("Erro: o nome completo deve ser informado.")
        return

    print("Tipos válidos: estudante, professor, funcionário")
    tipo = limpar_texto(input("Tipo de usuário: ")).lower()
    tipos_validos = ("estudante", "professor", "funcionario", "funcionário")
    if tipo not in tipos_validos:
        print("Erro: tipo de usuário inválido. Use estudante, professor ou funcionário.")
        return
    if tipo == "funcionario":
        tipo = "funcionário"

    vinculo = limpar_texto(input("Curso ou setor ao qual está vinculado: "))
    if not vinculo:
        print("Erro: o curso ou setor deve ser informado.")
        return

    novo_usuario = {
        "codigo": codigo,
        "nome": nome,
        "tipo": tipo,
        "vinculo": vinculo,
        "total_emprestimos": 0,
    }
    usuarios.append(novo_usuario)
    print(f"Usuário '{nome}' cadastrado com sucesso!")


def listar_livros(livros: list[dict]) -> None:
    """Exibe todos os livros cadastrados."""
    print("\n--- Lista de Livros ---")
    if not livros:
        print("Nenhum livro cadastrado no sistema.")
        return

    for livro in livros:
        print(
            f"Código: {livro['codigo']} | Título: {livro['titulo']} | "
            f"Autor: {livro['autor']} | Categoria: {livro['categoria']} | "
            f"Total: {livro['total_exemplares']} | Disponíveis: {livro['disponiveis']}"
        )


def listar_usuarios(usuarios: list[dict]) -> None:
    """Exibe todos os usuários cadastrados."""
    print("\n--- Lista de Usuários ---")
    if not usuarios:
        print("Nenhum usuário cadastrado no sistema.")
        return

    for usuario in usuarios:
        print(
            f"Código: {usuario['codigo']} | Nome: {usuario['nome']} | "
            f"Tipo: {usuario['tipo']} | Curso/Setor: {usuario['vinculo']} | "
            f"Empréstimos realizados: {usuario['total_emprestimos']}"
        )


def realizar_emprestimo(
    livros: list[dict],
    usuarios: list[dict],
    emprestimos: list[dict],
) -> None:
    """Registra um empréstimo de livro para um usuário."""
    print("\n--- Realizar Empréstimo ---")
    codigo_usuario = limpar_texto(input("Código do usuário: ")).upper()
    usuario = buscar_usuario(usuarios, codigo_usuario)
    if usuario is None:
        print("Erro: usuário não encontrado.")
        return

    codigo_livro = limpar_texto(input("Código do livro: ")).upper()
    livro = buscar_livro(livros, codigo_livro)
    if livro is None:
        print("Erro: livro não encontrado.")
        return

    if livro["disponiveis"] <= 0:
        print("Erro: não há exemplares disponíveis para empréstimo deste livro.")
        return

    dias = ler_inteiro_positivo("Quantidade de dias de empréstimo: ", minimo=1)
    if dias is None:
        return

    livro["disponiveis"] -= 1
    livro["total_emprestimos"] += 1
    usuario["total_emprestimos"] += 1

    emprestimos.append(
        {
            "codigo_usuario": usuario["codigo"],
            "codigo_livro": livro["codigo"],
            "dias": dias,
            "ativo": True,
        }
    )
    print(
        f"Empréstimo registrado com sucesso! Livro '{livro['titulo']}' "
        f"emprestado para '{usuario['nome']}' por {dias} dia(s)."
    )


def realizar_devolucao(
    livros: list[dict],
    usuarios: list[dict],
    emprestimos: list[dict],
    stats_globais: dict,
) -> None:
    """Registra a devolução de um livro emprestado ativamente."""
    print("\n--- Realizar Devolução ---")
    codigo_usuario = limpar_texto(input("Código do usuário: ")).upper()
    if buscar_usuario(usuarios, codigo_usuario) is None:
        print("Erro: usuário não encontrado.")
        return

    codigo_livro = limpar_texto(input("Código do livro: ")).upper()
    livro = buscar_livro(livros, codigo_livro)
    if livro is None:
        print("Erro: livro não encontrado.")
        return

    for emp in emprestimos:
        if (
            emp["codigo_usuario"] == codigo_usuario
            and emp["codigo_livro"] == codigo_livro
            and emp["ativo"]
        ):
            emp["ativo"] = False
            if livro["disponiveis"] < livro["total_exemplares"]:
                livro["disponiveis"] += 1
            stats_globais["devolucoes_realizadas"] += 1
            print(f"Devolução do livro '{livro['titulo']}' registrada com sucesso!")
            return

    print("Aviso: não existe empréstimo ativo correspondente para esse usuário e livro.")


def consultar_livro(livros: list[dict]) -> None:
    """Exibe a situação detalhada de um livro pelo código."""
    print("\n--- Consultar Situação de um Livro ---")
    codigo = limpar_texto(input("Informe o código do livro: ")).upper()
    livro = buscar_livro(livros, codigo)
    if livro is None:
        print("Livro não cadastrado com o código informado.")
        return

    emprestados = livro["total_exemplares"] - livro["disponiveis"]
    print(f"Código do livro: {livro['codigo']}")
    print(f"Título: {livro['titulo']}")
    print(f"Autor: {livro['autor']}")
    print(f"Categoria: {livro['categoria']}")
    print(f"Total de exemplares: {livro['total_exemplares']}")
    print(f"Exemplares disponíveis: {livro['disponiveis']}")
    print(f"Exemplares emprestados: {emprestados}")


def resumo_biblioteca(
    livros: list[dict],
    usuarios: list[dict],
    emprestimos: list[dict],
) -> None:
    """Exibe o resumo geral da biblioteca (Etapa 1)."""
    print("\n--- Resumo Geral da Biblioteca ---")
    total_livros = len(livros)
    total_usuarios = len(usuarios)
    emprestimos_ativos = sum(1 for emp in emprestimos if emp["ativo"])
    total_disponiveis = sum(livro["disponiveis"] for livro in livros)
    total_emprestados = sum(
        livro["total_exemplares"] - livro["disponiveis"] for livro in livros
    )

    print(f"Total de livros cadastrados: {total_livros}")
    print(f"Total de usuários cadastrados: {total_usuarios}")
    print(f"Total de empréstimos ativos: {emprestimos_ativos}")
    print(f"Total de exemplares disponíveis: {total_disponiveis}")
    print(f"Total de exemplares emprestados: {total_emprestados}")


def alterar_livro(livros: list[dict]) -> None:
    """Altera dados cadastrais de um livro, preservando o código e respeitando exemplares."""
    print("\n--- Alterar Cadastro de Livro ---")
    codigo = limpar_texto(input("Código do livro a alterar: ")).upper()
    livro = buscar_livro(livros, codigo)
    if livro is None:
        print("Erro: livro não encontrado.")
        return

    print(f"Editando livro de código '{livro['codigo']}' (o código não pode ser alterado).")
    novo_titulo = limpar_texto(input(f"Novo título [{livro['titulo']}]: "))
    if not novo_titulo:
        print("Erro: o título não pode ficar vazio.")
        return

    novo_autor = limpar_texto(input(f"Novo autor [{livro['autor']}]: "))
    if not novo_autor:
        print("Erro: o autor não pode ficar vazio.")
        return

    nova_categoria = limpar_texto(input(f"Nova categoria [{livro['categoria']}]: "))
    if not nova_categoria:
        print("Erro: a categoria não pode ficar vazia.")
        return

    exemplares_emprestados = livro["total_exemplares"] - livro["disponiveis"]
    novo_total = ler_inteiro_positivo(
        f"Nova quantidade total de exemplares (mínimo {max(1, exemplares_emprestados)}) [{livro['total_exemplares']}]: ",
        minimo=max(1, exemplares_emprestados),
    )
    if novo_total is None:
        return

    livro["titulo"] = novo_titulo
    livro["autor"] = novo_autor
    livro["categoria"] = nova_categoria
    livro["total_exemplares"] = novo_total
    livro["disponiveis"] = novo_total - exemplares_emprestados
    print("Cadastro do livro atualizado com sucesso!")


def alterar_usuario(usuarios: list[dict]) -> None:
    """Altera dados cadastrais de um usuário, preservando o código."""
    print("\n--- Alterar Cadastro de Usuário ---")
    codigo = limpar_texto(input("Código do usuário a alterar: ")).upper()
    usuario = buscar_usuario(usuarios, codigo)
    if usuario is None:
        print("Erro: usuário não encontrado.")
        return

    print(f"Editando usuário de código '{usuario['codigo']}' (o código não pode ser alterado).")
    novo_nome = limpar_texto(input(f"Novo nome completo [{usuario['nome']}]: "))
    if not novo_nome:
        print("Erro: o nome não pode ficar vazio.")
        return

    novo_tipo = limpar_texto(
        input(f"Novo tipo (estudante/professor/funcionário) [{usuario['tipo']}]: ")
    ).lower()
    if novo_tipo == "funcionario":
        novo_tipo = "funcionário"
    if novo_tipo not in ("estudante", "professor", "funcionário"):
        print("Erro: tipo de usuário inválido.")
        return

    novo_vinculo = limpar_texto(
        input(f"Novo curso ou setor [{usuario['vinculo']}]: ")
    )
    if not novo_vinculo:
        print("Erro: o curso ou setor não pode ficar vazio.")
        return

    usuario["nome"] = novo_nome
    usuario["tipo"] = novo_tipo
    usuario["vinculo"] = novo_vinculo
    print("Cadastro do usuário atualizado com sucesso!")


def excluir_livro(livros: list[dict], emprestimos: list[dict]) -> None:
    """Exclui um livro após validações de empréstimo ativo e confirmação."""
    print("\n--- Excluir Livro ---")
    codigo = limpar_texto(input("Código do livro a excluir: ")).upper()
    livro = buscar_livro(livros, codigo)
    if livro is None:
        print("Erro: livro não encontrado.")
        return

    if tem_emprestimo_ativo_livro(emprestimos, livro["codigo"]):
        print("Erro: não é possível excluir um livro que possui empréstimo ativo.")
        return

    confirmacao = limpar_texto(
        input(f"Confirma a exclusão do livro '{livro['titulo']}' ({livro['codigo']})? (s/n): ")
    ).lower()
    if confirmacao != "s":
        print("Exclusão cancelada.")
        return

    livros.remove(livro)
    print("Livro excluído com sucesso!")


def excluir_usuario(usuarios: list[dict], emprestimos: list[dict]) -> None:
    """Exclui um usuário após validações de empréstimo ativo e confirmação."""
    print("\n--- Excluir Usuário ---")
    codigo = limpar_texto(input("Código do usuário a excluir: ")).upper()
    usuario = buscar_usuario(usuarios, codigo)
    if usuario is None:
        print("Erro: usuário não encontrado.")
        return

    if tem_emprestimo_ativo_usuario(emprestimos, usuario["codigo"]):
        print("Erro: não é possível excluir um usuário que possui empréstimos ativos.")
        return

    confirmacao = limpar_texto(
        input(f"Confirma a exclusão do usuário '{usuario['nome']}' ({usuario['codigo']})? (s/n): ")
    ).lower()
    if confirmacao != "s":
        print("Exclusão cancelada.")
        return

    usuarios.remove(usuario)
    print("Usuário excluído com sucesso!")


def construir_matriz_movimentacao(
    usuarios: list[dict],
    livros: list[dict],
    emprestimos: list[dict],
) -> tuple[list[str], list[str], list[list[int]]]:
    """
    Constrói a matriz de movimentação de empréstimos como lista aninhada:
    linhas = usuários, colunas = livros, valores = quantidade de empréstimos.
    """
    codigos_usuarios = [u["codigo"] for u in usuarios]
    codigos_livros = [l["codigo"] for l in livros]

    matriz: list[list[int]] = [
        [0 for _ in range(len(codigos_livros))]
        for _ in range(len(codigos_usuarios))
    ]

    indice_usuario = {cod: idx for idx, cod in enumerate(codigos_usuarios)}
    indice_livro = {cod: idx for idx, cod in enumerate(codigos_livros)}

    for emp in emprestimos:
        u_idx = indice_usuario.get(emp["codigo_usuario"])
        l_idx = indice_livro.get(emp["codigo_livro"])
        if u_idx is not None and l_idx is not None:
            matriz[u_idx][l_idx] += 1

    return codigos_usuarios, codigos_livros, matriz


def exibir_matriz_movimentacao(
    usuarios: list[dict],
    livros: list[dict],
    emprestimos: list[dict],
) -> None:
    """Percorre e exibe a matriz de movimentação, totais por linha e totais por coluna."""
    print("\n--- Matriz de Movimentação (Usuários x Livros) ---")
    if not usuarios or not livros:
        print("É necessário ter ao menos um usuário e um livro cadastrados para exibir a matriz.")
        return

    cod_usuarios, cod_livros, matriz = construir_matriz_movimentacao(
        usuarios, livros, emprestimos
    )

    cabecalho = "Usr\\Liv | " + " | ".join(f"{cod:>5}" for cod in cod_livros) + " | Total"
    print(cabecalho)
    print("-" * len(cabecalho))

    totais_colunas = [0 for _ in range(len(cod_livros))]

    for i in range(len(matriz)):
        linha_str = f"{cod_usuarios[i]:<7} | "
        total_linha = 0
        for j in range(len(matriz[i])):
            valor = matriz[i][j]
            total_linha += valor
            totais_colunas[j] += valor
            linha_str += f"{valor:>5} | "
        linha_str += f"{total_linha:>5}"
        print(linha_str)

    print("-" * len(cabecalho))
    rodape = "Total   | " + " | ".join(f"{tot:>5}" for tot in totais_colunas) + f" | {sum(totais_colunas):>5}"
    print(rodape)


def somar_emprestimos_recursivo(quantidades: list[int]) -> int:
    """
    Soma recursivamente uma lista numérica de quantidades de empréstimos.
    - Caso-base: lista vazia retorna 0.
    - Chamada recursiva: primeiro elemento + soma recursiva do restante da lista.
    - Retorno acumulado: cada chamada soma seu valor ao retorno da chamada seguinte.
    """
    if len(quantidades) == 0:
        return 0
    return quantidades[0] + somar_emprestimos_recursivo(quantidades[1:])


def buscar_livro_recursivo(
    livros: list[dict],
    codigo_procurado: str,
    indice_atual: int,
) -> dict | None:
    """
    Busca um livro recursivamente pela lista sem usar 'for' nem 'while'.
    - Caso-base 1: índice fora da lista -> retorna None.
    - Caso-base 2: livro encontrado no índice atual -> retorna o dicionário do livro.
    - Chamada recursiva: avança para indice_atual + 1.
    """
    if indice_atual >= len(livros):
        return None
    if livros[indice_atual]["codigo"] == codigo_procurado.strip().upper():
        return livros[indice_atual]
    return buscar_livro_recursivo(livros, codigo_procurado, indice_atual + 1)


def consultar_analise_estatistica(
    livros: list[dict],
    usuarios: list[dict],
    emprestimos: list[dict],
) -> None:
    """Gera análise estatística de uso da biblioteca com tratamento para ausência de dados."""
    print("\n--- Análise Estatística de Uso da Biblioteca ---")
    quantidades_livros = [livro["total_emprestimos"] for livro in livros]
    total_emprestimos = somar_emprestimos_recursivo(quantidades_livros)

    total_exemplares = sum(livro["total_exemplares"] for livro in livros)
    total_disponiveis = sum(livro["disponiveis"] for livro in livros)
    total_emprestados = total_exemplares - total_disponiveis

    if total_exemplares > 0:
        perc_disponiveis = (total_disponiveis / total_exemplares) * 100
        perc_emprestados = (total_emprestados / total_exemplares) * 100
    else:
        perc_disponiveis = 0.0
        perc_emprestados = 0.0

    print(f"Total de empréstimos realizados: {total_emprestimos}")

    if len(usuarios) > 0:
        media_usuario = total_emprestimos / len(usuarios)
        print(f"Média de empréstimos por usuário: {media_usuario:.2f}")
    else:
        print("Média de empréstimos por usuário: N/A (sem usuários cadastrados)")

    if len(livros) > 0:
        media_livro = total_emprestimos / len(livros)
        print(f"Média de empréstimos por livro: {media_livro:.2f}")
    else:
        print("Média de empréstimos por livro: N/A (sem livros cadastrados)")

    if total_emprestimos == 0 or not emprestimos:
        print("Livro mais emprestado: Nenhum empréstimo registrado")
        print("Livro menos emprestado (com ao menos 1 empréstimo): Nenhum empréstimo registrado")
        print("Usuário que mais realizou empréstimos: Nenhum empréstimo registrado")
    else:
        livros_com_emp = [l for l in livros if l["total_emprestimos"] > 0]
        mais_emprestado = max(
            livros_com_emp,
            key=lambda l: (l["total_emprestimos"], -ord(l["titulo"][0].lower())),
        )
        menos_emprestado = min(
            livros_com_emp,
            key=lambda l: (l["total_emprestimos"], l["titulo"].lower()),
        )
        top_usuario = max(
            usuarios,
            key=lambda u: (u["total_emprestimos"], u["nome"].lower()),
        )

        print(
            f"Livro mais emprestado: {mais_emprestado['titulo']} "
            f"({mais_emprestado['total_emprestimos']} empréstimo(s))"
        )
        print(
            f"Livro menos emprestado (com >= 1 empréstimo): {menos_emprestado['titulo']} "
            f"({menos_emprestado['total_emprestimos']} empréstimo(s))"
        )
        print(
            f"Usuário que mais realizou empréstimos: {top_usuario['nome']} "
            f"({top_usuario['total_emprestimos']} empréstimo(s))"
        )

    print(f"Percentual de livros atualmente disponíveis: {perc_disponiveis:.2f}%")
    print(f"Percentual de livros atualmente emprestados: {perc_emprestados:.2f}%")


def gerar_ranking_livros(livros: list[dict]) -> None:
    """Gera ranking dinâmico em ordem decrescente de empréstimos; desempate por título A-Z."""
    print("\n--- Ranking de Livros Mais Emprestados ---")
    if not livros:
        print("Nenhum livro cadastrado para gerar ranking.")
        return

    ranking = sorted(
        livros,
        key=lambda l: (-l["total_emprestimos"], l["titulo"].lower()),
    )

    for pos, livro in enumerate(ranking, start=1):
        print(
            f"{pos}º lugar | Código: {livro['codigo']} | Título: {livro['titulo']} | "
            f"Autor: {livro['autor']} | Empréstimos: {livro['total_emprestimos']}"
        )


def executar_busca_recursiva(livros: list[dict]) -> None:
    """Executa consulta de livro utilizando buscar_livro_recursivo()."""
    print("\n--- Busca Recursiva de Livro ---")
    if not livros:
        print("Nenhum livro cadastrado.")
        return

    codigo = limpar_texto(input("Código do livro procurado: ")).upper()
    resultado = buscar_livro_recursivo(livros, codigo, 0)
    if resultado is None:
        print("Livro não encontrado (retorno: None).")
    else:
        print(
            f"Livro encontrado: [{resultado['codigo']}] {resultado['titulo']} - "
            f"{resultado['autor']} ({resultado['categoria']}) | "
            f"Disponíveis: {resultado['disponiveis']}/{resultado['total_exemplares']}"
        )


def consultar_soma_recursiva(livros: list[dict]) -> None:
    """Demonstra e exibe a soma recursiva dos empréstimos."""
    print("\n--- Soma Recursiva de Empréstimos ---")
    quantidades = [livro["total_emprestimos"] for livro in livros]
    total = somar_emprestimos_recursivo(quantidades)
    print(f"Lista de empréstimos por livro: {quantidades}")
    print(f"Total acumulado de empréstimos (recursivo): {total}")


def gerar_relatorio_consolidado(
    livros: list[dict],
    usuarios: list[dict],
    emprestimos: list[dict],
    stats_globais: dict,
) -> None:
    """Gera o relatório consolidado final da biblioteca (Requisito 15)."""
    print("\n--- Relatório Consolidado Final ---")
    total_livros = len(livros)
    total_usuarios = len(usuarios)
    total_emprestimos = somar_emprestimos_recursivo(
        [l["total_emprestimos"] for l in livros]
    )
    emprestimos_ativos = sum(1 for emp in emprestimos if emp["ativo"])
    devolucoes = stats_globais["devolucoes_realizadas"]

    print(f"Total de livros cadastrados: {total_livros}")
    print(f"Total de usuários cadastrados: {total_usuarios}")
    print(f"Total de empréstimos realizados: {total_emprestimos}")
    print(f"Total de empréstimos ativos: {emprestimos_ativos}")
    print(f"Total de devoluções realizadas: {devolucoes}")

    if total_emprestimos > 0 and livros:
        mais_emprestado = max(
            livros,
            key=lambda l: (l["total_emprestimos"], -ord(l["titulo"][0].lower())),
        )
        print(
            f"Livro mais emprestado: {mais_emprestado['titulo']} "
            f"({mais_emprestado['total_emprestimos']})"
        )
    else:
        print("Livro mais emprestado: Nenhum registro")

    if usuarios and any(u["total_emprestimos"] > 0 for u in usuarios):
        top_user = max(
            usuarios,
            key=lambda u: (u["total_emprestimos"], -ord(u["nome"][0].lower())),
        )
        print(
            f"Usuário que mais utilizou a biblioteca: {top_user['nome']} "
            f"({top_user['total_emprestimos']})"
        )
    else:
        print("Usuário que mais utilizou a biblioteca: Nenhum registro")

    if livros:
        contagem_cat: dict[str, int] = {}
        for livro in livros:
            cat = livro["categoria"]
            contagem_cat[cat] = contagem_cat.get(cat, 0) + 1

        categoria_top = max(
            contagem_cat.items(),
            key=lambda item: (item[1], -ord(item[0][0].lower())),
        )
        print(
            f"Categoria com maior quantidade de livros: {categoria_top[0]} "
            f"({categoria_top[1]})"
        )
        print("Quantidade de livros por categoria:")
        for cat, qtd in sorted(contagem_cat.items(), key=lambda x: x[0].lower()):
            print(f"  - {cat}: {qtd}")

        total_ex = sum(l["total_exemplares"] for l in livros)
        emp_ex = sum(l["total_exemplares"] - l["disponiveis"] for l in livros)
        perc_utilizacao = (emp_ex / total_ex * 100) if total_ex > 0 else 0.0
        print(f"Percentual de utilização do acervo: {perc_utilizacao:.2f}%")
    else:
        print("Categoria com maior quantidade de livros: N/A")
        print("Quantidade de livros por categoria: Nenhuma")
        print("Percentual de utilização do acervo: 0.00%")


def main() -> None:
    """Loop principal da aplicação BiblioPy."""
    livros: list[dict] = []
    usuarios: list[dict] = []
    emprestimos: list[dict] = []
    stats_globais = {"devolucoes_realizadas": 0}

    while True:
        exibir_menu()
        opcao = limpar_texto(input("Informe a opção desejada: "))

        match opcao:
            case "1":
                cadastrar_livro(livros)
            case "2":
                cadastrar_usuario(usuarios)
            case "3":
                listar_livros(livros)
            case "4":
                listar_usuarios(usuarios)
            case "5":
                realizar_emprestimo(livros, usuarios, emprestimos)
            case "6":
                realizar_devolucao(livros, usuarios, emprestimos, stats_globais)
            case "7":
                consultar_livro(livros)
            case "8":
                resumo_biblioteca(livros, usuarios, emprestimos)
            case "9":
                alterar_livro(livros)
            case "10":
                alterar_usuario(usuarios)
            case "11":
                excluir_livro(livros, emprestimos)
            case "12":
                excluir_usuario(usuarios, emprestimos)
            case "13":
                exibir_matriz_movimentacao(usuarios, livros, emprestimos)
            case "14":
                consultar_analise_estatistica(livros, usuarios, emprestimos)
            case "15":
                gerar_ranking_livros(livros)
            case "16":
                executar_busca_recursiva(livros)
            case "17":
                consultar_soma_recursiva(livros)
            case "18":
                gerar_relatorio_consolidado(livros, usuarios, emprestimos, stats_globais)
            case "0":
                print("Encerrando o BiblioPy. Até logo!")
                break
            case _:
                print("Opção inválida. Escolha uma opção do menu.")


if __name__ == "__main__":
    main()