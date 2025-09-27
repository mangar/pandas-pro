from faker import Faker

fake = Faker('pt_BR')


with open('../data/dados.csv', 'w') as file:
    file.write(f"ID,Nome,Email,Departamento,DataNascimento,Username,UltimoAcesso\n")

    for i in range(50):

        id = fake.random_int(min=1, max=1000)
        nome = fake.name()
        email = fake.email()
        departamento = fake.random_element(elements=('Vendas', 'Marketing', 'TI', 'Financeiro', 'Recursos Humanos'))
        data_nascimento = fake.date_of_birth(minimum_age=16, maximum_age=50).strftime('%d/%m/%Y')
        username = fake.user_name()
        ultimo_acesso = fake.random_element(elements=( fake.date_this_year().strftime('%d/%m/%Y %H:%M:%S'), '', None))

        line = f"{id},{nome},{email},{departamento},{data_nascimento},{username},{ultimo_acesso}"
        file.write(f"{line}\n")
        print(line)
        
    