# Enterprise Data Platform with GenAI

End-to-end cloud data platform for manufacturing analytics with RAG-based knowledge retrieval.

## Architecture

### Data Warehouse
![Data Warehouse Architecture](docs/data_warehouse_arch.png)

**Features:**
- Dimensional modeling (star schema)
- ETL pipeline with data quality validation
- Production analytics across 3 manufacturing plants

### RAG Pipeline
![RAG Pipeline Architecture](docs/rag_pipeline_arch.png)

**Features:**
- Local embeddings (sentence-transformers)
- FAISS vector search
- Engineering document Q&A system

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Language | Python 3.11 |
| Data Warehouse | SQLite (simulates Snowflake/BigQuery) |
| Vector Store | FAISS |
| Embeddings | sentence-transformers (all-MiniLM-L6-v2) |
| Data Processing | pandas, SQLAlchemy |

## Project Structure
```
enterprise-data-platform/
├── src/
│   ├── ingestion/         # ETL pipelines
│   ├── models/            # Data warehouse schema
│   ├── rag/               # RAG components
│   └── utils/             # Database connections
├── data/
│   ├── raw/               # Source database
│   ├── warehouse/         # Analytics warehouse
│   ├── documents/         # Engineering docs
│   └── embeddings/        # Vector embeddings
└── docs/                  # Architecture diagrams
```

## Quick Start

**1. Install dependencies:**
```bash
pip install -r requirements.txt
```

**2. Create source database:**
```bash
cd src/utils
python3 create_mes_schema.py
python3 generate_mes_data.py
```

**3. Run ETL pipeline:**
```bash
cd ../models
python3 create_warehouse_schema.py
python3 populate_date_dimension.py
cd ../ingestion
python3 etl_production.py
```

**4. Run analytics:**
```bash
python3 analytics_queries.py
```

**5. Test RAG system:**
```bash
cd ../rag
python3 rag_query.py
```

## Key Metrics

### Foundation & Production Analytics
- 100 production orders processed
- 3 plants, 95 products
- 100% data quality validation pass rate

### GenAI Knowledge Retrieval (RAG)
- 3 engineering documents indexed
- 384-dimensional embeddings
- <100ms semantic search latency

## Design Decisions

- **Star schema:** Optimized for analytical queries
- **Local embeddings:** Full data privacy, no API costs
- **ELT pattern:** Transform in warehouse for flexibility
- **SQLite:** Rapid prototyping, easy cloud migration path

## Cloud Migration Path

**Target:** AWS
- SQLite → Amazon Redshift
- Local files → S3
- Python scripts → AWS Glue
- FAISS → Amazon OpenSearch Service

---

**Author:** Shreyas Sonwane  
**Purpose:** Enterprise data engineering portfolio project