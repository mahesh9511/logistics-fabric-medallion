# Logistics Data Platform on Microsoft Fabric

Config-driven medallion (Bronze/Silver/Gold) pipeline built in Microsoft Fabric
as a hands-on implementation of a course project.

## Architecture
```mermaid
flowchart LR
  CSV[CSV files] --> B[Bronze Lakehouse<br/>Delta tables]
  CFG[(Warehouse DW<br/>config tables)] --> B
  B --> S[Silver Lakehouse<br/>renamed, typed, defaulted]
  CFG --> S
  S --> G[Gold Lakehouse<br/>dim + fact]
  CFG --> G
  P[Data Pipeline] -.runs in order.-> B
```

## What it does
- Bronze: loads CSVs from `Files/Raw/in/<Entity>` into Delta tables with audit columns, then archives files
- Silver: renames columns, applies null defaults and type casting from a `Column_Mapping` table (200 rows)
- Gold: `DIM_ACCOUNT_DETAILS` and `FACT_EQUIPMENT` with surrogate keys and a lbs-to-kg measure
- Pipeline: 3 chained notebook activities, passing the pipeline run ID into every layer, with retries

## Validation
Row counts (30 / 113), duplicate and null checks, and ID reconciliation across layers (0 mismatches).

## Not implemented (yet)
Incremental loads, file tracker, deduplication, SCD, Lookup/ForEach orchestration, CI/CD.

## Tech
Microsoft Fabric (Lakehouse, Warehouse, Data Pipelines, Notebooks), PySpark, Spark SQL, T-SQL, Delta Lake.

## Data
Source CSVs are not included. See `data/README.md` for the schema.