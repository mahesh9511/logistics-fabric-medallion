"""Generate small SYNTHETIC Account / Equipment CSVs with the same headers as the course data.
No real records are used. Usage:  python data/generate_sample_data.py   ->  data/sample/Account.csv, data/sample/Equipment.csv
Upload the two files to the lakehouse folders Files/Raw/in/Account and Files/Raw/in/Equipment.
"""
import csv, os, random, string
random.seed(42)
ACCOUNT_COLS = ['Id', 'IsDeleted', 'MasterRecordId', 'Name', 'Type', 'ParentId', 'BillingStreet', 'BillingCity', 'BillingState', 'BillingPostalCode', 'BillingCountry', 'BillingStateCode', 'BillingCountryCode', 'BillingLatitude', 'BillingLongitude', 'BillingGeocodeAccuracy', 'ShippingStreet', 'ShippingCity', 'ShippingState', 'ShippingPostalCode', 'ShippingCountry', 'ShippingStateCode', 'ShippingCountryCode', 'ShippingLatitude', 'ShippingLongitude', 'ShippingGeocodeAccuracy', 'Phone', 'Fax', 'AccountNumber', 'Website', 'PhotoUrl', 'Sic', 'Industry', 'AnnualRevenue', 'NumberOfEmployees', 'Ownership', 'TickerSymbol', 'Description', 'Rating', 'Site', 'CurrencyIsoCode', 'OwnerId', 'CreatedDate', 'CreatedById', 'LastModifiedDate', 'LastModifiedById', 'SystemModstamp', 'LastViewedDate', 'LastReferencedDate', 'IsPartner', 'IsCustomerPortal', 'ChannelProgramName', 'ChannelProgramLevelName', 'Jigsaw', 'JigsawCompanyId', 'AccountSource', 'SicDesc', 'rtms__TMS_Type__c', 'rtms__TMS_Type_for_Sharing__c', 'rtms__Transportation_Profile__c', 'rtms__UN_Location_Code__c', 'Account_Supported_by_Team__c', 'Remit_To__c', 'Is_Remit_To__c', 'AcctSeed__Account_Payable_Terms__c', 'AcctSeed__Accounting_Active__c', 'AcctSeed__Accounting_Type__c', 'AcctSeed__Activity_Statement_Format__c', 'AcctSeed__Alternate_Payee_Name__c', 'AcctSeed__Billing_Contact__c', 'AcctSeed__Billing_Days_Due__c', 'AcctSeed__Billing_Discount_Days_Due__c', 'AcctSeed__Billing_Discount_Percent__c', 'AcctSeed__Billing_Format__c', 'AcctSeed__Billing_Terms_Name__c', 'AcctSeed__Credit_Card_Vendor__c', 'AcctSeed__Default_1099_Box__c', 'AcctSeed__Default_Expense_GL_Account__c', 'AcctSeed__Discount_Days_Due__c', 'AcctSeed__Discount_Percent__c', 'AcctSeed__File_Import_Match_Name__c', 'AcctSeed__GL_Account_Variable_1__c', 'AcctSeed__GL_Account_Variable_2__c', 'AcctSeed__GL_Account_Variable_3__c', 'AcctSeed__GL_Account_Variable_4__c', 'AcctSeed__Outstanding_Statement_Format__c', 'AcctSeed__Shipping_Contact__c', 'AcctSeed__Stripe_Customer_Id__c', 'AcctSeed__Taxpayer_Identification_Number__c', 'AcctSeed__X1099_Vendor__c', 'Customer_Abbreviation__c', 'Bill_To_Abbreviation__c', 'Mail_To_Abbreviation__c', 'Salesperson__c', 'Territory__c', 'Is_Bill_To__c', 'Is_Mail_To__c', 'Do_Not_Use__c', 'Payment_Type__c', 'Contract_Date__c', 'Remittance_Account_Abbr__c', 'Inside_Sales_Rep__c', 'Customer_Sales_Rep2__c', 'New_Customer_Date__c', 'Carrier_Abbreviation__c', 'Vendor_Abbreviation__c', 'Payment_Type_Notes__c', 'AcctSeed__Last_Statement_Sent__c', 'AcctSeed__Statement_Needed__c', 'Billing_Type__c', 'AcctSeed__Entity_Use_Code__c', 'AcctSeed__Exemption_Number__c', 'AcctSeed__VAT_Business_Identification_Number__c', 'Shipping_State_Code__c', 'Client_SCAC_ID__c', 'FourKites_Customer_Load_Tracking__c', 'rtms__DBA_Name__c', 'MC__c', 'US_DOT__c', 'Macropoint_ELD_Value__c', 'Trimble_Customer_Load_Tracking__c', 'BDS_Group_Email__c', 'DOZISF__ZoomInfo_First_Updated__c', 'rtms__Default_Payment_Method__c', 'includeStopInformation__c', 'AcctSeed__Default_Form_1099_Box__c', 'AcctSeed__Default_Form_Category_Id__c', 'DOZISF__ZoomInfo_Id__c', 'DOZISF__ZoomInfo_Last_Updated__c', 'EDI_Customer__c', 'EDI_Trading_Partner_ID__c', 'Total_Reward_Points__c', 'Total_Carrier_Load_Points__c', 'DRIV_Password__c', 'rtms__Customer_Sales_Rep__c', 'rtms__Posting_City__c', 'rtms__Posting_State_Province__c', 'ShippingPostalCode_5__c', 'Carrier_18_char_ID__c', 'rtms__Timezone__c', 'Total_Loads_MTD__c', 'Customer_Account_Type__c', 'factor_uuid__c', 'Quickpay__c', 'ACCTID__c', 'rtms__Accounting_Status__c', 'Auto_ID__c', 'rtms__Shipping_Latitude_for_Reports__c', 'rtms__Shipping_Longitude_for_Reports__c', 'Payment_Method_Type__c', 'AcctSeed__AS_Pay_Type__c', 'AcctSeed__Aggregate_by_Payee__c', 'AcctSeed__Enable_Payment_Services__c', 'AcctSeed__Last_Payment_Services_Sync_Date__c', 'AcctSeed__Payment_Services_Enrollment_Status__c', 'AcctSeed__Payment_Services_Vendor_ID__c', 'Managed_Transportation_Provider__c']
EQUIPMENT_COLS = ['CreatedById', 'CreatedDate', 'CurrencyIsoCode', 'Id', 'IsDeleted', 'LastModifiedById', 'LastModifiedDate', 'Name', 'OwnerId', 'SystemModstamp', 'Blue_Yonder_Code__c', 'Blue_Yonder_Mode__c', 'Border_Connect_Trailer_Code__c', 'Carrier_Application__c', 'Category__c', 'DAT_Posting__c', 'Dimension_Units__c', 'Enabled__c', 'Height__c', 'ISO_Size_Type__c', 'ISO_Type_Group__c', 'Length__c', 'Max_Pallets__c', 'Max_Volume__c', 'Max_Weight__c', 'Mode__c', 'Post_Everywhere_Posting__c', 'TEU__c', 'Tare_Weight__c', 'TransCore_Posting__c', 'Trucker_Tools_Posting__c', 'Truckstop_Posting__c', 'Volume_Units__c', 'Weight_Units__c', 'Width__c']
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample")
os.makedirs(OUT, exist_ok=True)

def sf_id(prefix):                       # Salesforce-style 18-char id
    return prefix + "".join(random.choices(string.ascii_letters + string.digits, k=15))
def ts():
    return f"{random.randint(2018, 2025)}-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}T10:00:00.000+0000"

CITIES = [("Dallas", "TX"), ("Chicago", "IL"), ("Atlanta", "GA"), ("Denver", "CO"), ("Memphis", "TN")]
def account(i):
    r = dict.fromkeys(ACCOUNT_COLS, "")
    city, st = random.choice(CITIES)
    r.update(Id=sf_id("0010a00001"), IsDeleted="FALSE", Name=f"Sample Logistics {i:03d} LLC",
             BillingStreet=f"{random.randint(100, 9999)} Demo Street", BillingCity=city, BillingState=st,
             BillingCountryCode="US", CurrencyIsoCode="USD", OwnerId=sf_id("0050a00000"),
             Phone=random.choice(["", "555-01%02d" % random.randint(0, 99)]),   # ~half blank -> exercises the 'NA' default
             CreatedDate=ts(), SystemModstamp=ts())
    return r

CATS = {"Van": (45000, 53), "Flatbed": (48000, 0), "Reefer": (44000, 26), "Specialized": (60000, 0), "Ocean/Intermodal": (67000, 0)}
def equipment(i):
    r = dict.fromkeys(EQUIPMENT_COLS, "")
    cat = random.choice(list(CATS)); w, p = CATS[cat]
    r.update(Id=sf_id("a0V0a00000"), IsDeleted="FALSE", Name=f"{cat} Sample {i:03d}", Category__c=cat,
             Max_Weight__c=str(w), Weight_Units__c="lbs", Volume_Units__c="Cubic Feet",
             Max_Pallets__c=str(p) if p else "", CurrencyIsoCode="USD", Enabled__c="TRUE",
             CreatedDate=ts(), SystemModstamp=ts(), OwnerId=sf_id("0050a00000"))
    return r

for name, cols, fn, n in [("Account", ACCOUNT_COLS, account, 30), ("Equipment", EQUIPMENT_COLS, equipment, 113)]:
    with open(os.path.join(OUT, name + ".csv"), "w", newline="", encoding="utf-8") as f:
        wr = csv.DictWriter(f, fieldnames=cols); wr.writeheader()
        for i in range(1, n + 1): wr.writerow(fn(i))
    print(name, n, "rows")
