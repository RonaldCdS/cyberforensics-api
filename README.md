CyberForensics API ⚖️💻
Sistema de gerenciamento de dados e registros para equipes de computação forense e perícia criminal. A API foi desenvolvida para estruturar e centralizar as informações de analistas e peritos em campo, garantindo integridade e rastreabilidade dos dados.

🔍 1. Descrição do Domínio
O domínio do sistema compreende o gerenciamento de recursos humanos e credenciais dentro de uma unidade de Perícia Computacional Forense. Os atores principais são os Peritos Criminais / Analistas Forenses. Cada profissional possui uma identificação única (matrícula/badge), um cargo específico e atribuições legais no ecossistema forense. O sistema visa mitigar falhas de homônimos e acessos não autorizados mantendo um cadastro único, imutável em chaves primárias e auditável.

📊 2. Diagrama Entidade-Relacionamento (ER)
Como a aplicação mapeia os dados diretamente no PostgreSQL, a estrutura lógica da tabela física forensic_analysts segue o modelo abaixo (representação em texto ASCII):

+-------------------------------------------------------+
|                   forensic_analysts                   |
+-------------------------------------------------------+
| PK | id           | UUID         | Gerado pelo banco  |
| UK | badge_number | VARCHAR(100) | Matrícula (Única)  |
|    | name         | VARCHAR(255) | Nome completo      |
|    | role         | VARCHAR(100) | Cargo do perito    |
+-------------------------------------------------------+

🛠️ 3. Decisões de Design Relevantes
Arquitetura em Camadas (Layered Architecture): O projeto foi segmentado utilizando os padrões de mercado para FastAPI (core, models, schemas), separando a lógica de rotas da definição de tabelas do banco e da camada de validação e serialização de dados.

Chaves Primárias em UUID (Universally Unique Identifier): Em ambientes forenses, a previsibilidade de IDs sequenciais (1, 2, 3...) pode expor dados ou facilitar ataques de enumeração. Optou-se por utilizar UUID v4 gerado pelo banco para garantir aleatoriedade e segurança nas URLs.

Validação em Duas Camadas: O Pydantic (schemas) atua na borda da aplicação validando os tipos de dados logo na entrada da requisição HTTP (não gastando processamento do banco com JSON malformado), enquanto o SQLAlchemy (models) e as restrições do PostgreSQL garantem a consistência e integridade referencial na persistência.

Evolução do Entendimento do Domínio (Migration 2): A segunda migração foi necessária porque o entendimento inicial do domínio ignorou o cargo/função do analista dentro da equipe. Percebeu-se que, no cenário forense, separar o Perito de Campo do Analista de Laboratório por meio da coluna role é um requisito de negócio indispensável para auditoria. A migração alterou o esquema do banco de forma segura sem corromper os dados existentes.

Tratamento de Concorrência (Race Condition): O comportamento correto do sistema para evitar colisões invisíveis de dados em atualizações simultâneas do mesmo perito é o uso de Lock Otimista (Optimistic Locking). Uma coluna de controle (version ou updated_at) impede que a segunda requisição sobrescreva as alterações da primeira sem antes verificar o estado atualizado, retornando um erro 409 Conflict.

📜 4. Regras de Negócio e Cenários de Borda
RN01 - Unicidade de Matrícula (Badge Number): Não é permitido o cadastro de dois analistas/peritos com o mesmo número de matrícula (badge_number). O sistema intercepta o conflito no banco de dados e retorna o status HTTP 400 Bad Request.

RN02 - Persistência Imutável de Auditoria: O id do perito criminal é gerado automaticamente pelo servidor no momento da inserção, impedindo que o cliente web force ou manipule chaves primárias existentes.

Cenários de Borda Tratados:
Tentativa de Duplicação de Credencial Forense: Tratado via restrição UNIQUE na coluna badge_number do banco de dados, impedindo fraudes ou registros duplicados de agentes.

Exclusão de Perito Vinculado a Evidências (Entidade Pai com Filhos): Em sistemas forenses, dados não podem ser deletados fisicamente do banco (DELETE FROM), pois isso quebraria o histórico de auditoria jurídica de quem coletou as provas no passado. O sistema adota a estratégia de Soft Delete (Exclusão Lógica), desativando o acesso do usuário através de uma flag is_active: false mas mantendo o registro histórico intacto.

Modificação em Estado Terminal: Um perito com status "Desligado" ou "Inativo" entra em um estado terminal de cadastro. Qualquer tentativa de modificar seus dados via rota PUT/PATCH é bloqueada na camada de serviço com um erro HTTP 403 Forbidden, protegendo a integridade dos dados históricos daquele agente.

🚀 5. Como Rodar Localmente
Siga os passos abaixo para subir o ambiente isolado via containers:

Pré-requisitos
Ter o Docker e o Docker Compose instalados e rodando na máquina.

Passo 1: Iniciar os Containers (API e Banco de Dados)
Na raiz do projeto (onde está o arquivo docker-compose.yml), execute o comando para buildar a imagem e iniciar os serviços:
docker compose up --build

Mantenha este terminal aberto para visualizar os logs em tempo real.

Passo 2: Aplicar as Migrações do Banco de Dados
Com o sistema ativo, abra um segundo terminal na mesma pasta e execute o comando do Alembic para sincronizar e criar as tabelas no PostgreSQL:
docker compose exec api alembic upgrade head

Passo 3: Acessar a Documentação
A API expõe a interface interativa do Swagger para testes de payloads na seguinte URL:

Swagger UI: http://localhost:8000/docs

Payload de Exemplo para Teste (POST /analysts/):
{
"name": "Ronald Carvalho",
"badge_number": "PC-RJ-2026",
"role": "Perito Criminal Forense"
}

📁 6. Estilo e Estrutura do Projeto
cyberforensics-api/

alembic/            - Configurações e histórico de migrações do banco

app/                - Código-fonte da aplicação

core/             - Configurações de banco de dados e segurança

models/           - Modelos do SQLAlchemy (Tabelas)

schemas/          - Schemas do Pydantic (Validação de dados)

main.py           - Ponto de entrada da API e rotas

Dockerfile          - Receita de build do container da API

docker-compose.yml  - Orquestração da API e do PostgreSQL

requirements.txt    - Dependências do Python