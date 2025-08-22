import numpy as np

def calculate(list):
    """
    Accepts a list of 9 numbers and reshapes it into a 3x3 matrix.
    Calculates mean, variance, standard deviation,
    max, min and sum for each column, each row, and for the whole matrix.
    Returns a dictionary with the results.
    """
    
    # checa tamanho da lista
    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")
    
    # vira matriz 3x3
    matrix = np.array(list).reshape(3, 3)

    # por coluna
    mean_cols = np.mean(matrix, axis=0).tolist()
    var_cols  = np.var(matrix, axis=0).tolist()
    std_cols  = np.std(matrix, axis=0).tolist()
    max_cols  = np.max(matrix, axis=0).tolist()
    min_cols  = np.min(matrix, axis=0).tolist()
    sum_cols  = np.sum(matrix, axis=0).tolist()

    # por linha
    mean_rows = np.mean(matrix, axis=1).tolist()
    var_rows  = np.var(matrix, axis=1).tolist()
    std_rows  = np.std(matrix, axis=1).tolist()
    max_rows  = np.max(matrix, axis=1).tolist()
    min_rows  = np.min(matrix, axis=1).tolist()
    sum_rows  = np.sum(matrix, axis=1).tolist()

    # total
    mean_all = float(np.mean(matrix))
    var_all  = float(np.var(matrix))
    std_all  = float(np.std(matrix))
    max_all  = int(np.max(matrix))
    min_all  = int(np.min(matrix))
    sum_all  = int(np.sum(matrix))

    # dicionário final
    calculations = {
        'mean': [mean_cols, mean_rows, mean_all],
        'variance': [var_cols, var_rows, var_all],
        'standard deviation': [std_cols, std_rows, std_all],
        'max': [max_cols, max_rows, max_all],
        'min': [min_cols, min_rows, min_all],
        'sum': [sum_cols, sum_rows, sum_all]
    }

    return calculations
