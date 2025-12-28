import requests
import pandas as pd

# Acesso
file_format = "json"
query = "display_title=brazil"
wb_api_url = f"https://search.worldbank.org/api/v3/wds?format={file_format}&{query}&fl=docdt,count"

# Extração
def get_docs():
    response = requests.get(wb_api_url, timeout=10)
    response.raise_for_status()
    return response.json()

docs = get_docs()

# Transformação/Enriquecimento
# Preparação do dataframe de documentos
docs_df = pd.DataFrame(docs)
docs_df.drop(["rows", "os", "page", "total"], axis=1, inplace=True)
docs_df.drop(["facets"], inplace=True)
docs_df.reset_index(inplace=True)
docs_df.rename(columns={"index":"external_id"}, inplace=True)

# Criação de um dataframe com resumos gerados por OpenAI
summary_dict = {
    "D40078751": "Define como serão planejadas e executadas as compras públicas para modernizar processos administrativos e aumentar a eficiência da gestão no Piauí.",
    "D40078698": "Avalia o progresso da implementação do Novo Bolsa Família, analisando resultados, desafios e ajustes na execução do programa de transferência de renda.",
    "D40078810": "Acompanha a execução do programa de gestão rodoviária em Mato Grosso do Sul, com foco em segurança viária, resiliência climática e manutenção sustentável.",
    "D40078515": "Apresenta o início da implementação do projeto ASL Xingu, voltado à redução de emissões e ao desenvolvimento sustentável na região.",
    "D40078372": "Analisa o andamento do programa de gestão de rodovias no Espírito Santo, destacando melhorias em segurança, resiliência e desempenho da infraestrutura.",
    "D40075243": "Descreve a segunda fase do projeto que apoia agricultores familiares na Paraíba, fortalecendo produção sustentável, acesso a mercados e adaptação climática.",
    "D40077697": "Detalha o planejamento de aquisições para estruturar um programa nacional de transformação do sistema agroalimentar, com foco em sustentabilidade e produtividade.",
    "D40077498": "Atualiza o planejamento de compras do projeto Progestão Piauí, alinhando aquisições às metas de eficiência e modernização da gestão pública.",
    "D40077607": "Organiza as aquisições de um projeto voltado à bioeconomia, restauração florestal e agricultura de baixo carbono na Amazônia e no Cerrado.",
    "D40077217": "Define as aquisições necessárias para executar ações de fortalecimento dos sistemas de saúde e proteção social no estado do Piauí."
}
summary_df = pd.DataFrame(
    summary_dict.items(),
    columns=["external_id", "summary"]
)

# Enriquecimento do dataframe de documentos
final_df = docs_df.merge(
    summary_df,
    on="external_id",
    how="left"
)

# Carregamento
final_df.set_index("external_id").to_json(
    "worldbank_docs_df.json",
    orient="index",
    force_ascii=False,
    indent=2
)