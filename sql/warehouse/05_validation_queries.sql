-- Validation checks. Run in Warehouse DW (cross-lakehouse 3-part names) or on each lakehouse SQL analytics endpoint.
-- Table/column name case: if your endpoint is case-sensitive, match the case you see in the Explorer.
-- Values noted in comments are the results observed on the course sample data (30 accounts, 113 equipment rows).

-- 1) Row counts per layer  (expected: Account 30/30/30, Equipment 113/113/113)
SELECT 'bronze.account'  AS tbl, COUNT(*) AS cnt FROM bronze.dbo.account
UNION ALL SELECT 'silver.Account',  COUNT(*) FROM silver.dbo.Account
UNION ALL SELECT 'gold.DIM_ACCOUNT_DETAILS', COUNT(*) FROM gold.dbo.DIM_ACCOUNT_DETAILS
UNION ALL SELECT 'bronze.equipment', COUNT(*) FROM bronze.dbo.equipment
UNION ALL SELECT 'silver.Equipment', COUNT(*) FROM silver.dbo.Equipment
UNION ALL SELECT 'gold.FACT_EQUIPMENT', COUNT(*) FROM gold.dbo.FACT_EQUIPMENT;

-- 2) Duplicate business keys (expected: 0 rows each)
SELECT ACCOUNT_CODE,   COUNT(*) c FROM gold.dbo.DIM_ACCOUNT_DETAILS GROUP BY ACCOUNT_CODE   HAVING COUNT(*) > 1;
SELECT EQUIPMENT_CODE, COUNT(*) c FROM gold.dbo.FACT_EQUIPMENT      GROUP BY EQUIPMENT_CODE HAVING COUNT(*) > 1;

-- 3) Null checks on keys (expected: 0)
SELECT COUNT(*) AS null_keys FROM gold.dbo.DIM_ACCOUNT_DETAILS WHERE ACCOUNT_KEY IS NULL OR ACCOUNT_CODE IS NULL;
SELECT COUNT(*) AS null_keys FROM gold.dbo.FACT_EQUIPMENT      WHERE EQUIPMENT_KEY IS NULL OR EQUIPMENT_CODE IS NULL;

-- 4) Null defaults applied in Silver (Phone had 12 NULLs in Bronze -> 'NA' in Silver)
SELECT COUNT(*) AS phone_na FROM silver.dbo.Account WHERE PHONE = 'NA';          -- 12 on sample data

-- 5) Equipment by category and weight units
SELECT EQUIPMENT_CATEGORY, COUNT(*) AS cnt FROM gold.dbo.FACT_EQUIPMENT GROUP BY EQUIPMENT_CATEGORY ORDER BY cnt DESC;
SELECT WEIGHT_UNITS, COUNT(*) AS cnt FROM silver.dbo.Equipment GROUP BY WEIGHT_UNITS;   -- all 'lbs' on sample data

-- 6) Bronze vs Silver reconciliation (expected: 0 mismatches)
SELECT COUNT(*) AS mismatches
FROM bronze.dbo.account b
FULL OUTER JOIN silver.dbo.Account s ON b.Id = s.ID
WHERE b.Id IS NULL OR s.ID IS NULL;

-- 7) Silver vs Gold reconciliation (expected: 0 mismatches, deleted rows excluded)
SELECT COUNT(*) AS mismatches
FROM (SELECT ID FROM silver.dbo.Equipment WHERE ISDELETED = 0) s
FULL OUTER JOIN gold.dbo.FACT_EQUIPMENT g ON s.ID = g.EQUIPMENT_CODE
WHERE s.ID IS NULL OR g.EQUIPMENT_CODE IS NULL;

-- 8) Unit conversion check: kg = lbs * 0.45359237 (expected: 0 rows)
SELECT EQUIPMENT_CODE, EQUIPMENT_MAX_WEIGHT, EQUIPMENT_MAX_WEIGHT_IN_KG
FROM gold.dbo.FACT_EQUIPMENT
WHERE ABS(EQUIPMENT_MAX_WEIGHT_IN_KG - ROUND(EQUIPMENT_MAX_WEIGHT * 0.45359237, 2)) > 0.05;

-- 9) Total weight in lbs (5132250 on sample data)
SELECT SUM(EQUIPMENT_MAX_WEIGHT) AS total_lbs FROM gold.dbo.FACT_EQUIPMENT;

-- 10) Lineage: which pipeline run loaded the rows (needs the Spark notebook 20_validation_checks, or query via endpoint)
SELECT ADDED_BY AS run_id, COUNT(*) AS cnt FROM gold.dbo.FACT_EQUIPMENT GROUP BY ADDED_BY;
