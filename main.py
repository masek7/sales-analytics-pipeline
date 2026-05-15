import pandas as pd


def read_df(path, usecols, skiprows = None):
    df = pd.read_csv(path, usecols= usecols, skiprows =skiprows)
    return df

def business_rule(df, values, column):
    df = df[df[column].isin(values)]
    return df

def standard_key(df, column):
    df[column] = (((df[column]
                        .str.upper()
                        .str.replace('-', '', regex=False))
                        .str.replace(' ', '', regex=False))
                        .str.replace('_', '', regex=False))
    return df

def rename_column(df, new_name):
    df = df.rename(columns = new_name)
    return df

def drop_null(df, column):
    df_cleanead = df.dropna(subset=[column])
    return df_cleanead


usecols_vendas = ['Order ID', 'SKU','Qty', 'Amount', 'currency', 'Status']
usecols_custos = ['Sku', 'TP']
usecols_despesas = ['Expance', 'Unnamed: 3']

#LENDO ARQUIVOS
df_sales = read_df('amazonDS/Amazon Sale Report.csv', usecols_vendas)
df_cost = read_df('amazonDS/May-2022.csv', usecols_custos)
df_expense = read_df('amazonDS/Expense IIGF.csv', usecols_despesas, [1])

#RENOMEANDO COLUNAS
df_sales = rename_column(df_sales, {'Order ID':'order_id', 'SKU':'sku', 'Qty':'qty', 'Amount':'amount', 'Status':'status'})
df_cost = rename_column(df_cost, {'Sku':'sku', 'TP':'tp'})
df_expense = rename_column(df_expense,{'Expance':'expense', 'Unnamed: 3':'expense_cost'})

df_sales = standard_key(df_sales, 'sku')

valid_values = ['Shipped','Shipped - Delivered to Buyer','Shipped - Out for Delivery', 'Shipped - Picked Up','Shipping']
df_sales = business_rule(df_sales, valid_values, 'status'),
df_cost = standard_key(df_cost,'sku')
df_expense = drop_null(df_expense,'expense')






