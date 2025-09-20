import pandas as pd
import numpy as np

def array2excel(array, filename='dados.xlsx', sheet_name='Dados'):
    """
    Converte um array para Excel usando pandas
    
    Args:
        array: numpy array, lista ou qualquer estrutura compatível
        filename: nome do arquivo Excel
        sheet_name: nome da planilha
    """
    # Se for um array 1D, converte para 2D (coluna)
    if len(np.array(array).shape) == 1:
        df = pd.DataFrame(array, columns=['Valores'])
    else:
        # Para arrays 2D, cada coluna será uma coluna no Excel
        df = pd.DataFrame(array, columns=[f'Coluna_{i+1}' for i in range(array.shape[1])])
    
    # Salva no Excel
    df.to_excel(filename, sheet_name=sheet_name, index=False)
    print(f"Array salvo em {filename} na planilha '{sheet_name}'")


if __name__ == "__main__":
    # Exemplo 1: Array 1D simples
    array_1d = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    array2excel(array_1d, 'arr_simples_export.xlsx')
    
    # Exemplo 2: Array 2D (matriz)
    array_2d = np.array([
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
        [10, 11, 12]
    ])
    array2excel(array_2d, 'arr_matriz_export.xlsx')