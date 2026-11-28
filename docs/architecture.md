# Architecture

```mermaid
flowchart LR
  CSV[CSV files<br/>Files/Raw/in/Entity] --> B[(Bronze lakehouse<br/>all-string Delta + audit cols)]
  CFG[(Warehouse DW<br/>CONFIGURATION tables)] --> B
  B --> S[(Silver lakehouse<br/>renamed, defaulted, typed)]
  CFG --> S
  S --> G[(Gold lakehouse<br/>DIM_ACCOUNT_DETAILS, FACT_EQUIPMENT)]
  CFG --> G
  P[Data Pipeline<br/>file_data_master_pl] -. runs in order .-> B
```

## Config tables (Warehouse `DW`, schema `CONFIGURATION`)
| Table | Drives |
|---|---|
| `OBJECTS_CONFIGURATION_TABLE` | which entities/folders Bronze loads (`IS_RUN`, `FOLDER_PATH`) |
| `SILVER_CONFIGURATION_TABLE` | Bronze->Silver table names, key, load type |
| `Column_Mapping` (200 rows) | rename, null default (`VALUE`), cast (`TARGET_DATATYPE`) |
| `GOLD_OBJECTS_CONFIGURATION` | Gold targets, key, column list |
| `pipeline_run_status` | created, not used by the notebooks |

## Run order
1. Warehouse: `sql/warehouse/01..04`  2. Notebooks `00`, `01`, `02` (DDL)  3. Upload CSVs  4. Pipeline (or notebooks `10`, `11`, `12`)  5. `20_validation_checks` + `sql/warehouse/05`

## Not implemented (yet)
Incremental load / MERGE path was written but not run; deduplication; stable surrogate keys; run-status logging; alerting.
