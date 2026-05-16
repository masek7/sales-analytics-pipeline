import pandas as pd
import numpy as np

#func uteis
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

def create_mock_cost(df_sales, column_sku):
    rng = np.random.default_rng(3)
    unique_sku = df_sales[column_sku].dropna().unique()

    df_mock = pd.DataFrame({column_sku:unique_sku})

    df_mock['tp'] = rng.integers(100,500, size =len(unique_sku))
    return df_mock

def report(df):
    group = df.groupby(pd.Grouper(key='date', freq='ME')).agg(
        total_cogs=('cogs','sum'),
        total_amount=('amount', 'sum')
    )
    group['gross_margin'] = group['total_amount'] - group['total_cogs']

    return group

def pl_final(initial_report, expense):

    total_amount = initial_report['total_amount'].sum()
    total_cogs = initial_report['total_cogs'].sum()
    gross_margin = initial_report['gross_margin'].sum()
    ope_expense = expense['expense_cost'].sum()
    real_np = gross_margin - ope_expense

    values = {'total_amount': total_amount,
              'total_cogs': total_cogs,
              'gross_margin': gross_margin,
              'operational_expense': ope_expense,
              'real_net_profit': real_np}
    final_report = pd.DataFrame([values])

    return final_report

#usecols definidos
usecols_vendas = ['Order ID', 'SKU','Qty', 'Amount', 'currency', 'Status','Date']
usecols_custos = ['Sku', 'TP']
usecols_despesas = ['Expance', 'Unnamed: 3']

#LENDO ARQUIVOS
df_sales = read_df('amazonDS/Amazon Sale Report.csv', usecols_vendas)
df_expense = read_df('amazonDS/Expense IIGF.csv', usecols_despesas, [1])

#RENOMEANDO COLUNAS
df_sales = rename_column(df_sales, {'Order ID':'order_id', 'SKU':'sku', 'Qty':'qty', 'Amount':'amount', 'Status':'status', 'Date':'date'})
df_expense = rename_column(df_expense,{'Expance':'expense', 'Unnamed: 3':'expense_cost'})
df_sales = standard_key(df_sales, 'sku')

#mock para df_cost
df_cost = create_mock_cost(df_sales, 'sku')

#aplicando regra de negócio
valid_values = ['Shipped','Shipped - Delivered to Buyer','Shipped - Out for Delivery', 'Shipped - Picked Up','Shipping']
df_sales = business_rule(df_sales, valid_values, 'status')

#tratando nulos
df_expense = drop_null(df_expense,'expense')
df_sales = drop_null(df_sales, 'qty')
df_sales = drop_null(df_sales, 'amount')

#deduplicando base
df_sales.drop_duplicates(subset=['order_id'],inplace=True)

#verificando tamanho para garantir não duplicação de linhas
print(df_sales.shape)


#criação de base granular
df_consolidated = pd.merge(df_sales, df_cost, on='sku', how='left')




df_consolidated['date'] = pd.to_datetime(df_consolidated['date'], format="%m-%d-%y")
df_consolidated['cogs'] = df_consolidated['qty'] * df_consolidated['tp']

#verificando tamanho para garantir não duplicação de linhas
print(df_consolidated.shape)

df_consolidated.to_csv('base_granular.csv', index=False)

#soma do total de custos operacionais
df_expense['expense_cost'].sum()


business_df = report(df_consolidated)
final_df = pl_final(business_df, df_expense)
final_df.to_csv('final_relatory.csv', index=False)
