# Equipment - source schema and Silver mapping

CSV columns: **35**. Bronze stores all of them as `string`; Silver applies the mapping below (from `sql/warehouse/03_column_mapping.sql`).

| # | CSV column | Source type | Silver column | Silver type | Null default |
|---|---|---|---|---|---|
| 1 | `Id` | id(18) | `ID` | STRING |  |
| 2 | `OwnerId` | reference(18) | `OWNERID` | STRING |  |
| 3 | `IsDeleted` | boolean(0) | `ISDELETED` | BOOLEAN |  |
| 4 | `Name` | string(80) | `NAME` | STRING |  |
| 5 | `CurrencyIsoCode` | picklist(3) | `CURRENCYISOCODE` | STRING |  |
| 6 | `CreatedDate` | datetime(0) | `CREATEDDATE` | TIMESTAMP |  |
| 7 | `CreatedById` | reference(18) | `CREATEDBYID` | STRING |  |
| 8 | `LastModifiedDate` | datetime(0) | `LASTMODIFIEDDATE` | TIMESTAMP |  |
| 9 | `LastModifiedById` | reference(18) | `LASTMODIFIEDBYID` | STRING |  |
| 10 | `SystemModstamp` | datetime(0) | `SYSTEMMODSTAMP` | TIMESTAMP |  |
| 11 | `Category__c` | picklist(255) | `CATEGORY` | STRING |  |
| 12 | `Enabled__c` | boolean(0) | `ENABLED` | BOOLEAN |  |
| 13 | `Max_Pallets__c` | double(0) | `MAX_PALLETS` | FLOAT |  |
| 14 | `Max_Volume__c` | double(0) | `MAX_VOLUME` | FLOAT |  |
| 15 | `Max_Weight__c` | double(0) | `MAX_WEIGHT` | FLOAT |  |
| 16 | `Volume_Units__c` | picklist(255) | `VOLUME_UNITS` | STRING |  |
| 17 | `Weight_Units__c` | picklist(255) | `WEIGHT_UNITS` | STRING |  |
| 18 | `ISO_Size_Type__c` | string(4) | `ISO_SIZE_TYPE` | STRING |  |
| 19 | `ISO_Type_Group__c` | string(4) | `ISO_TYPE_GROUP` | STRING |  |
| 20 | `Tare_Weight__c` | double(0) | `TARE_WEIGHT` | FLOAT |  |
| 21 | `TEU__c` | double(0) | `TEU` | FLOAT |  |
| 22 | `DAT_Posting__c` | string(50) | `DAT_POSTING` | STRING |  |
| 23 | `Dimension_Units__c` | picklist(255) | `DIMENSION_UNITS` | STRING |  |
| 24 | `Height__c` | double(0) | `HEIGHT` | FLOAT |  |
| 25 | `Length__c` | double(0) | `LENGTH` | FLOAT |  |
| 26 | `Post_Everywhere_Posting__c` | string(50) | `POST_EVERYWHERE_POSTING` | STRING |  |
| 27 | `Truckstop_Posting__c` | string(50) | `TRUCKSTOP_POSTING` | STRING |  |
| 28 | `Width__c` | double(0) | `WIDTH` | FLOAT |  |
| 29 | `TransCore_Posting__c` | string(50) | `TRANSCORE_POSTING` | STRING |  |
| 30 | `Carrier_Application__c` | boolean(0) | `CARRIER_APPLICATION` | BOOLEAN |  |
| 31 | `Mode__c` | multipicklist(4099) | `MODE` | STRING | NA |
| 32 | `Trucker_Tools_Posting__c` | string(50) | `TRUCKER_TOOLS_POSTING` | STRING |  |
| 33 | `Blue_Yonder_Code__c` | string(50) | `BLUE_YONDER_CODE` | STRING |  |
| 34 | `Blue_Yonder_Mode__c` | reference(18) | `BLUE_YONDER_MODE` | STRING |  |
| 35 | `Border_Connect_Trailer_Code__c` | picklist(255) | `BORDER_CONNECT_TRAILER_CODE` | STRING |  |

Audit columns added by the pipeline: `Added_By`, `Added_On`, `Modified_By`, `Modified_On`.
