import pandas as pd
import os
import glob
from loguru import logger

# função que ler e consolida o json 
path = 'data/*.json'

def mesclar_arquivos_json(padrao_diretorio: str) -> pd.DataFrame:
    
    logger.info(f"Buscando os arquivos JSON no diretório com o padrão: {padrao_diretorio}")

    file_paths = glob.glob(padrao_diretorio)

    if not file_paths:
        logger.warning(f"Nenhum arquivo encontrado em: {padrao_diretorio}")
        return pd.DataFrame() # para retornar um dataframe vazio 

    df_list = []

    for file_path in file_paths:
        df = pd.read_json(file_path)
        df_list.append(df)

    merged_df = pd.concat(df_list,ignore_index=True)

    logger.success(f"{len(file_path)} arquivos mesclados. Ttoal de linhas {len(merged_df)}")
    
    return merged_df

# função que transforma 
def kpi_total_vendas(df: pd.DataFrame) -> pd.DataFrame:
    logger.info("Calculando a coluna 'total' (venda * quantidade)...")
    
    if df.empty:
        logger.warning("DataFrame Vazio recebido")
        return df
    
    df["Total"] = df["Venda"] * df["Quantidade"]
    return df
 
# funcao que da load em csv ou parquet
def salvar_dados(df: pd.DataFrame, format_saida: list):
    if df.empty:
        logger.warning("DataFrame vazio. Nenhum arquivo será salvo")
        return
    
    for formato in format_saida:
        if formato == 'csv':
            df.to_csv("data/dados.csv", index=False)
            logger.success("Arquivo salvo com sucesso em: data/dados.csv")
        elif formato == 'parquet':
            df.to_parquet("data/dados.parquet")
            logger.success("Arquivo salvo com sucesso em: data/dados.parquet")

@logger.catch
def pipeline_calcular_vendas(caminho_entrada: str, formato_saida: list):
    logger.info("=== Iniciando processamento do Pipeline de vendas ===")
    
    meu_dataframe = mesclar_arquivos_json(caminho_entrada)
    df_total = kpi_total_vendas(meu_dataframe)
    salvar_dados(df_total, formato_saida)
    
    logger.info("=== Pipeline concluído com sucesso ===\n")

if __name__ == "__main__":
    pipeline_calcular_vendas(
        caminho_entrada='data/*.json', 
        formato_saida=["parquet", "csv"]
    )