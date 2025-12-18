import pandas as pd
import os

# ETL Pipeline Simulation for Data Engineering Vacancy
# Objetivo: Demonstrar leitura, limpeza e exportação de dados.

def extract_data(file_path):
    """Extração: Lê o dataset bruto (CSV)."""
    if not os.path.exists(file_path):
        print(f"[ERRO] Arquivo {file_path} não encontrado.")
        return None
    
    print("--- 1. Extração Iniciada ---")
    df = pd.read_csv(file_path)
    print(f"Sucesso: {len(df)} linhas carregadas.")
    return df

def transform_data(df):
    """Transformação: Limpeza de nulos e criação de métricas."""
    print("--- 2. Transformação Iniciada ---")
    
    # Remove dados inc
    df_clean = df.dropna()
    
    # Criação de Coluna Calculada
    if 'price' in df_clean.columns and 'quantity' in df_clean.columns:
        df_clean['total_revenue'] = df_clean['price'] * df_clean['quantity']
        
    print(f"Sucesso: Dados limpos. Linhas válidas: {len(df_clean)}")
    return df_clean

def load_data(df, output_path):
    """Carga: Salva o arquivo processado para Analytics."""
    print("--- 3. Carga Iniciada ---")
    df.to_csv(output_path, index=False)
    print(f"Pipeline Finalizado! Arquivo salvo em: {output_path}")

if __name__ == "__main__":
    # Geração de dados dummy para teste
    input_file = "sales_raw.csv"
    output_file = "sales_report_final.csv"
    
    # CSV falso 
    data = {
        'date': ['2024-01-01', '2024-01-02', None, '2024-01-04'],
        'product': ['Server Dell', 'Cisco Switch', 'Mouse', 'Monitor'],
        'price': [15000.00, 4500.00, 50.00, 1200.00],
        'quantity': [2, 5, None, 10]
    }
    pd.DataFrame(data).to_csv(input_file, index=False)

    raw = extract_data(input_file)
    if raw is not None:
        clean = transform_data(raw)
        load_data(clean, output_file)
