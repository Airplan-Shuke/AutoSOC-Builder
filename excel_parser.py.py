import pandas as pd

def parse_register_excel(file_path):

    df = pd.read_excel(file_path, sheet_name='Registers')
    
    df['RegName'] = df['RegName'].fillna(method='ffill')
    df['Offset'] = df['Offset'].fillna(method='ffill')
    
    ral_data = {"registers": []}
    grouped = df.groupby('RegName')
    
    for reg_name, group in grouped:
        reg_dict = {
            "name": reg_name,
            "offset": group['Offset'].iloc[0],
            "fields": []
        }
        for _, row in group.iterrows():
            reg_dict["fields"].append({
                "name": row['FieldName'],
                "bits": str(row['BitRange']),
                "access": row['Access'],
                "reset": row['ResetVal']
            })
        ral_data["registers"].append(reg_dict)
        
    return ral_data