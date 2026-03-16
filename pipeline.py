import sys
from loguru import logger
from etl import pipeline_calcular_vendas

logger.remove()


logger.add(
    sys.stderr, 
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan> - <level>{message}</level>"
)

logger.add("logs/pipeline_vendas.log", rotation="10 MB", level="INFO")

if __name__ == "__main__":
    pipeline_calcular_vendas(
        caminho_entrada='data/*.json', 
        formato_saida=["parquet", "csv"]
    )