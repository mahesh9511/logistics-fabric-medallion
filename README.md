# Logistics Data Platform on Microsoft Fabric

A config-driven **medallion (Bronze → Silver → Gold)** data pipeline built on Microsoft Fabric. It is a hands-on re-implementation of a course project, rebuilt step by step in my own Fabric trial workspace, with several defects in the reference code found and fixed along the way (see [What I changed](#what-i-changed-vs-the-course-reference)).

![Pipeline run succeeded](docs/images/03_pipeline_run_succeeded.png)

## Architecture

```mermaid
flowchart LR
  CSV[CSV files<br/>Files/Raw/in/Entity] --> B[(Bronze lakehouse<br/>all-string Delta + audit cols)]
  CFG[(Warehouse DW<br/>CONFIGURATION tables)] --> B
  B --> S[(Silver lakehouse<br/>renamed, defaulted, typed)]
  CFG --> S
  S --> G[(Gold lakehouse<br/>DIM_ACCOUNT_DETAILS<br/>FACT_EQUIPMENT)]
  CFG --> G
  P[Data Pipeline<br/>file_data_master_pl] -. runs in order .-> B
```

| Layer | What happens | Notebook |
|---|---|---|
| Bronze | Reads CSVs from `Files/Raw/in/<Entity>` into Delta tables (all strings) and adds audit columns; archives processed files to `Files/Processed/<Entity>` | `10_load_bronze` |
| Silver | Renames columns, applies null defaults and casts types, all driven by a 200-row `Column_Mapping` table; full load (TRUNCATE + INSERT) | `11_bronze_to_silver` |
| Gold | Builds `DIM_ACCOUNT_DETAILS` and `FACT_EQUIPMENT` with surrogate keys and a lbs → kg measure (× 0.45359237) | `12_silver_to_gold` |
| Orchestration | Pipeline with 3 chained Notebook activities, run ID passed to every layer, retry 2 × 120 s | `file_data_master_pl` |

![Workspace items](docs/images/01_workspace_items.png)
![Pipeline canvas](docs/images/02_pipeline_canvas.png)

## Metadata-driven design

Behaviour is controlled from tables in the Warehouse `DW` (schema `CONFIGURATION`), not hard-coded in notebooks:

| Config table | Controls |
|---|---|
| `OBJECTS_CONFIGURATION_TABLE` | Which entities and folders Bronze loads (`IS_RUN`, `FOLDER_PATH`) |
| `SILVER_CONFIGURATION_TABLE` | Bronze → Silver table names, key column, load type |
| `Column_Mapping` | Column rename, null default (`VALUE`) and target data type |
| `GOLD_OBJECTS_CONFIGURATION` | Gold targets, key column and column list |

Adding a column or changing a default is a config change, not a code change.

## Data

Two entities from a logistics (Salesforce-style) source: **Account** (157 columns, 30 rows) and **Equipment** (35 columns, 113 rows). The original course files are not published here; see [`data/`](data/) for schemas and a script that generates synthetic CSVs with the same headers.

## Validation

Checks live in [`sql/warehouse/05_validation_queries.sql`](sql/warehouse/05_validation_queries.sql) and [`notebooks/20_validation_checks.ipynb`](notebooks/20_validation_checks.ipynb). Results on the course data:

- Row counts match across layers: Account 30 / 30 / 30, Equipment 113 / 113 / 113
- No duplicate business keys in Gold; Bronze ↔ Silver and Silver ↔ Gold reconciliation found 0 mismatches
- Null defaults applied (12 blank phone numbers became `NA` in Silver)
- kg conversion verified against `lbs × 0.45359237`; total capacity 5,132,250 lbs
- Same pipeline run ID appears in `Added_By` across all three layers

![Validation counts](docs/images/04_validation_counts.png)
![Reconciliation results](docs/images/05_reconciliation_results.png)

## What I changed vs the course reference

Found while rebuilding and testing the reference notebooks:

- Null defaults and type casts were computed but the results were discarded; now assigned
- Temp view was created before casting; now created after
- MERGE insert values did not follow the target column order; fixed (MERGE path written but not run)
- Gold loader used a global variable instead of its parameter; Gold MERGE skipped only one key column
- Hard-coded run ID `"1234"` replaced by `@pipeline().RunId` passed from the pipeline
- Gold target names changed from `DW.GOLD.*` to `gold.dbo.*` (they are lakehouse Delta tables)
- Config column lists referenced columns that do not exist in the source; regenerated from `Column_Mapping`
- Added `IS_RUN = 1` filter in Bronze, retries on pipeline activities after HTTP 430 `TooManyRequestsForCapacity` on trial capacity

## Not implemented (yet)

- Incremental load (MERGE path exists but only full loads were run)
- Deduplication, schema-drift handling
- Stable surrogate keys (regenerated on each full load)
- Run-status logging (`pipeline_run_status` table is created but unused), alerting

## Repository layout

```
notebooks/      00-02 DDL, 10 load bronze, 11 bronze→silver, 12 silver→gold, 20 validation
sql/warehouse/  config tables (01-04) and validation queries (05)
pipeline/       pipeline definition (IDs replaced by placeholders) + notes
docs/           architecture notes and screenshots
data/           schemas and synthetic-data generator
```

## How to run

1. In Warehouse `DW`: `CREATE SCHEMA CONFIGURATION;` then run `sql/warehouse/01` to `04`
2. Create lakehouses `bronze`, `silver`, `gold` (schema-enabled); run notebooks `00`, `01`, `02`
3. Generate or provide CSVs and upload to `Files/Raw/in/Account` and `Files/Raw/in/Equipment` in `bronze`
4. Create a pipeline with three Notebook activities (`10` → `11` → `12`), passing `@pipeline().RunId` to parameter `masterPipelineRunID`
5. Run it, then check with notebook `20` and `sql/warehouse/05`

## Tech stack

Microsoft Fabric (Lakehouse, Warehouse, Data Pipeline, Notebooks), PySpark, Spark SQL, T-SQL, Delta Lake, Git/GitHub

## Note

Built as a learning project from a course reference solution, on a Fabric trial capacity. The design is from the course; the rebuild, testing and fixes listed above are my work.
