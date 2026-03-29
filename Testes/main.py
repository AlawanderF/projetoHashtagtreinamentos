import pandas as pd

data = {
    'nome' : ['alawander', 'brenda', 'lucas'],
    'idade' : [22, 14, 23]
}

df = pd.DataFrame(data)

df['profissão'] = ['Desenvolvedor', 'Estudante', 'Advogado']
print(df)