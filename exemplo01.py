import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt


# python -m venv venv
# source ./venv/Scripts/Activate
# pip install pandas numpy
# pip install matplotlib

# obtendo os dados 
# iso-8859-1 | uff-8 | latin1 | cp1252
try:
    print('Obtendo os dados...')

    ENDERECO_DADOS ='https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

    df_ocorrencias = pd.read_csv(ENDERECO_DADOS, sep=';', encoding='iso-8859-1')

    # Filtrando por ano  ( método IsIn())
    df_ocorrencias = df_ocorrencias[ 
        (df_ocorrencias['ano']== 2022) |
        (df_ocorrencias['ano']== 2023)

    ]

    # delimitando as variáveis 
    df_roubo_veiculo = df_ocorrencias[['munic','roubo_veiculo']].isin([[2020, 2021, 2023, 2024, 2025]])

    # Filtrando por região = Baixada Fluminense 
    df_roubo_veiculo = df_ocorrencias [df_ocorrencias['regiao'] == 'Baixada Fluminense']

    # agrupando e quantificando as variaveis quantitativas 

    df_roubo_veiculo= df_roubo_veiculo.groupby('munic', as_index= False)['roubo_veiculo'].sum()
    
    # ordenando em decrescente :
    df_roubo_veiculo = df_roubo_veiculo.sort_values(by='roubo_veiculo', ascending=False)

    print(df_roubo_veiculo)

except Exception as e:
    print(f'Erro ao obter os dados:{e}')


# Obtendo informações 
try:
    print('Obtendo informações a cerca dos roubos de veículos...')
    array_roubo_veiculo = np.array(df_roubo_veiculo['roubo_veiculo'])

    media_roubo_veiculo = np.mean(array_roubo_veiculo)
    mediana_roubo_veiculo = np.median(array_roubo_veiculo)
    distancia = abs((media_roubo_veiculo - mediana_roubo_veiculo)/mediana_roubo_veiculo * 100)

    print('\nMedidas de tendência Central')
    print(40*'=')
    print(f'Media:{media_roubo_veiculo}')
    print(f'Mediana:{mediana_roubo_veiculo}')
    print(f'Distância entre média e mediana :{distancia}%')


    # Obtendo os quartis )
    q1 = np.quantile(array_roubo_veiculo,0.25)
    q2 = np.quantile(array_roubo_veiculo,0.50)
    q3 = np.quantile(array_roubo_veiculo,0.75)


    print('\nMedidas de Posição')
    print(40*'=')
    print(f'Q1:{q1}')
    print(f'Q2:{q2}')
    print(f'Q3:{q3}')


# menores
    df_roubo_veiculo_menores=df_roubo_veiculo[df_roubo_veiculo['roubo_veiculo']< q1]

# maiores 
    df_roubo_veiculo_maiores=df_roubo_veiculo[df_roubo_veiculo['roubo_veiculo']> q3]
    
    print('\nMunicípios com Mais roubos')
    print(40*'=')
    print(df_roubo_veiculo_maiores)

    print('\nMunicípios com Menos roubos')
    print(40*'=')
    # ordem decrescente
    print(df_roubo_veiculo_menores.sort_values(by='roubo_veiculo',ascending=True))








except Exception as e:
    print(f'Erro ao calcular as informações...')

  
  
  
  
    # Medidas de dispersão - Amplitude total
try:
    # Amplitude Total = maior_valor - menor_valor
    # Quanto mais próximo de zero, maior a homogeneidade dos dados 
    # Se for igual a zero, todos os dados são iguais
    # Quanto mais próximo do maior valor, maior a dispersão
    
    maximo = np.max(array_roubo_veiculo)
    minimo = np.min(array_roubo_veiculo)
    amplitude = maximo - minimo

    print('\nMedidas de Dispersão')
    print(40*'=')
    print(f'Máximo: {maximo}')
    print(f'Mínimo: {minimo} ')
    print(f'Amplitude Total: {amplitude}')



except Exception as e:
    print(f'Erro ao calcular medidas de dispersão  {e}')


# Outliers

try:
# IQR  ( Intervalo interquartil)
# É a aplitude dos 50% mais centrais
# IQR = q3 -q1
# Ele ignora os valores mais extremos, máximo e minimo estão fora.
# Não sofre influência dos extremos 
# Quanto mais próximo de q3, maior a dispersão 
# Se for igual a zero, todos os dados são iguais

    iqr = q3 - q1

    # print(f'\nIQR:{iqr}')

    # limite inferior 
    limite_inferior = q1 - (1.5 * iqr)

    # limite superior 
    limite_superior = q3 + (1.5 * iqr)
    
    
    # Outliers
    df_roubo_veiculo_outliers_superiores = df_roubo_veiculo[df_roubo_veiculo['roubo_veiculo'] > limite_superior]
    df_roubo_veiculo_outliers_inferiores = df_roubo_veiculo[df_roubo_veiculo['roubo_veiculo'] < limite_inferior]


    print('\nMedidas:')
    print(40*'=')
    print(f'Minimo: {minimo}')
    print(f'Limite inferior: {limite_inferior}')
    print(f'Q1:{q1}')
    print(f'Q2:{q2}') # mediana
    print(f'Q3:{q3}')
    print(f'IQR:{iqr}')
    print(f'Máximo: {maximo}')
    print(f'Limite superior: {limite_superior}')


    print('\nOutliers Superiores')
    print(40*'=')
    if len(df_roubo_veiculo_outliers_superiores)== 0:
        print('Não existe ouliers superiores')
    else:
        print(df_roubo_veiculo_outliers_superiores)

    print('\nOutliers Inferiores')
    print(40*'=')
    if len(df_roubo_veiculo_outliers_inferiores)== 0:
        print('Não existe ouliers inferiores')
    else:
        print(df_roubo_veiculo_outliers_inferiores)

   
except Exception as e:
    print(f'Erro ao calcular Outliers {e}')

# Visulizando os dados 

# try:
#     # mostrando cidades com maiores roubos 
#     plt.figure(figsize=(16, 20))
#     df_roubo_veiculo_maiores = df_roubo_veiculo_maiores.sort_values(by='roubo_veiculo', ascending=True)
#     plt.barh(df_roubo_veiculo_maiores['munic'], df_roubo_veiculo_maiores['roubo_veiculo'])
#     plt.title('Cidades com maiores casos de roubos')
#     plt.show()



# except Exception as e:
#     print(f'Erro ao plotar gráfico: {e}')


    # Calculando Assimetria 

try:
    # Assimetria
    # Medida que indica como os dados estão distribuidos em torno do valor central 
    # Estão distribuidos em torno do centro ? 
    # Existe uma quantidade maior de registros altos ou baixos ? 
    # Para que lado está o peso. 
    # A medida é usada para descrever o grau de simetria ou assimetria ?


    # Interpretação ( Pontos de Observação ):
    # Assimetria > 1 : Positiva Alta 
    # Valores Altos puxando a média para cima.
    # A média tende a ser maior que a mediana 


    # Assimetria  entre 0.5 e 1 : Positiva moderada  
    # Há calda à direita, mas é acentuada 
    
    # Assimetria entre - 0.5 e 0.5 : Distribuição simétrica
    # Tendência de dados equilibrados 
    # A média, a mediana, a moda tenha valores próximos 

    # Assimertia entre -1 e -0.5 : Negativa moderada 
    # Há calda à esquerda , mas é menos acentuada

    # Assimetria < -1 : Negativa Alta 
    # Valores baixo puxando a média para baixo 
    # A média tende a ser menor que a mediana 

    assimetria = df_roubo_veiculo['roubo_veiculo'].skew()


    # Curtose de Fisher ( Padrão do pandas)
    # Descreve o formato da distribuição
    # Nos ajuda a entender como os dados estão concentrados, 
    # Se  próximo a média , ou mais espalhados.
    # Pode indicar outliers.

    # Interpretação :
    # Curtose = 0 ( Mesocúrtica)
    # Concentração moderada no centro 
    # Extremos com menos relevância

    # Curtose > 0 (leptcúrtica)
    # Pico más alto 
    # Mais valores próximo a média 
    # Comum ter outliers bem pesados 

    # Curtose < 0 (platicúrtica)
    # Pico mais achatado 
    # Dados mais espalhados
    # Poucos extremos, mas pode haver outliers 


    curtose = df_roubo_veiculo['roubo_veiculo'].kurtosis()

    print(f'\nMedidas de Distribuição')
    print(40*'=')
    print(f'Assimetria : {assimetria}')
    print(f'Curtose:{curtose}')

         
except Exception as e:
    print(f'Erro ao calcular medida de distribuição:{e}')


# Medidas de dispersão 'Variabilidade'
try:
    print('Calculando a Variabilidade dos dados')
    # Variância
    # É uma medida para observar a dispersão dos dados 
    # Observa-se em relaçãõ a média 
    # É a média dos quadrados, das diferenças entre cada valor e média 
    # Obs : o resultado da variãncia está elevado ao quadrado 

    # Interpretação:
    # Quanto maior a variãncia, maior vai ser o afastamento dos valores em relação a média.
    # Nesse caso, a variância elevada indica alta dispersão.
    variancia= np.var(array_roubo_veiculo)


    distancia_var_media = variancia /( media_roubo_veiculo**2) * 100

    # Desvio Padrão
    # É a raiz quadrada da variância
    # É a normalização da variância. Por isso é mais fácil a interpretação 
    # Apresentar o quanto os dados estão afastados da média, tanto para mais, quanto para menos.
    desvio_padrao = np.std(array_roubo_veiculo) 
    

    # Coeficiente de Variação 
    # É a magnitude do desvio padrão em relação a média 
    coef_variacao = desvio_padrao / media_roubo_veiculo 




    print(f'\nMedidas de Dispersão')
    print(40*'=')
    print(f'Variância : {variancia}')
    print(f'Distância entre média e variância: {distancia_var_media} %')
    print(f'Desvio Padrão: {desvio_padrao}')
    print(f'Coeficiente de Variação: {coef_variacao}')


except Exception as e:
    print(f'Erro ao calcular a dispersão{e}')

    
    # Visualizando os dados
try:
    # mostrando cidade com maiores roubos
    # plt.figure(figsize=(16, 8))
    plt.subplots(2, 2, figsize=(16, 8))

    # 1 Maiores
    plt.subplot(2, 2, 1)    
    df_roubo_veiculo_maiores = (
        df_roubo_veiculo_maiores.sort_values(by='roubo_veiculo', ascending=False)
        .head(10)
        .sort_values(by='roubo_veiculo', ascending=True)
    )

    # df_roubo_veiculo .srt.slice(0,10) - abreviar para 10 letras somente 

    plt.bar(df_roubo_veiculo_maiores['munic'], df_roubo_veiculo_maiores['roubo_veiculo'])

    plt.barh(df_roubo_veiculo_maiores['munic'], df_roubo_veiculo_maiores['roubo_veiculo'])
    plt.title('Cidades com maiores casos de roubos')
    plt.xticks(rotation=45, ha='right')

    # Rotúlo de dados
    deslocamento = max(df_roubo_veiculo_maiores['roubo_veiculo']) * 0.01
    

    for i, valor in enumerate(df_roubo_veiculo_maiores['roubo_veiculo']):
        plt.text(
            i,  # posição x
            valor,# posição y
            f'{valor:,}',
            ha='left',
            fontsize=8
        )
           


    plt.title('Cidades com maiores casos de roubos')


    # 2 Menores
    plt.subplot(2, 2, 2) 
    plt.hist(array_roubo_veiculo, bins=394)
    plt.axvline(media_roubo_veiculo, color='green', linewidth=1)
    plt.axvline(mediana_roubo_veiculo, color='orange', linewidth=1)

    contagens,limites = np.histogram(array_roubo_veiculo,bins=394)


    print('\nFaixas do histograma') 
    for i in range(len(contagens)):
        if contagens [i] > 0:
            print(
                f'Faixa {i+1}:'
                f'{limites[i]:.0f} até {limites[i+1]:.0f}roubos:'
                f'=>{contagens[1]} municipios'
            
        )

    # Posição 3 - Boxplot
    plt.subplot(2, 2, 3) 

    # showfliers=False - retira outliers

    plt.boxplot(array_roubo_veiculo, vert=False, showmeans=True)
    plt.title('Boxplot dos roubos por Municípios')


    #  Posição 4 - Medidas estatísticas 
    plt.subplot(2, 2, 4) 
    plt.text(0.1, 0.9, f'Média: {media_roubo_veiculo}', fontsize=10)
    plt.text(0.1, 0.8, f'Mediana: {mediana_roubo_veiculo}', fontsize=10)
    plt.text(0.1, 0.7, f'Distância: {distancia}', fontsize=10)
    plt.text(0.1, 0.6, f'Menor valor: {minimo}', fontsize=10)
    plt.text(0.1, 0.5, f'Limite inferior: {maximo}', fontsize=10)
    plt.text(0.1, 0.4, f'Q1: {q1}', fontsize=10)
    plt.text(0.1, 0.3, f'Q3: {q3}', fontsize=10)
    plt.text(0.1, 0.2, f'Limite superior: {limite_superior}', fontsize=10)
    plt.text(0.1, 0.1, f'Maior valor: {maximo}', fontsize=10)
    plt.text(0.1, 0.0, f'Amplitude Total: {amplitude}', fontsize=10)

    plt.text(0.5, 0.9, f'Assimetria: {assimetria}', fontsize=10)
    plt.text(0.5, 0.8, f'Curtose: {curtose}', fontsize=10)
    plt.text(0.5, 0.7, f'Variância: {variancia}', fontsize=10)
    plt.text(0.5, 0.6, f'Distância Variância: {distancia_var_media} %', fontsize=10)
    plt.text(0.5, 0.5, f'Desvio Padrão: {desvio_padrao}', fontsize=10)
    plt.text(0.5, 0.4, f'Coef. de Variação: {coef_variacao} %', fontsize=10)

    

    plt.title('Resumo Estatístico')

    plt.axis('off')
    plt.tight_layout()

    plt.show()
    
    
# Fontsize é o tamanho da fonte 
    
except Exception as e:
    print(f'Erro ao plotar gráfico: {e}')
