# Sistema de Gerenciamento de Notas de Alunos

print("=== Sistema de Gerenciamento de Notas ===")

# Lista principal que armazenará os dados de todos os alunos
turma = []

# Pergunta quantos alunos serão cadastrados
quantidade_alunos = int(input("Quantos alunos deseja cadastrar? "))

# Laço para cadastrar os alunos
for i in range(quantidade_alunos):
    print(f"\n--- Cadastro do {i + 1}º aluno ---")
    nome = input("Nome do aluno: ")

    # Lista para armazenar as notas do aluno
    notas = []
    for j in range(1, 4):
        nota = float(input(f"Digite a {j}ª nota (0 a 10): "))
        notas.append(nota)

    # Cálculo da média
    media = sum(notas) / 3

    # Verificação da situação do aluno
    if media >= 7.0:
        situacao = "Aprovado"
    elif media >= 5.0:
        situacao = "Recuperação"
    else:
        situacao = "Reprovado"

    # Armazena os dados do aluno em uma estrutura organizada
    aluno = [nome, notas, media, situacao]
    turma.append(aluno)

# Exibição do boletim final
print("\n===== Boletim da Turma =====")
for aluno in turma:
    print(f"\nAluno: {aluno[0]}")
    print(f"Notas: {aluno[1]}")
    print(f"Média: {aluno[2]:.2f}")
    print(f"Situação: {aluno[3]}")

print("\n=== Fim do relatório ===")
