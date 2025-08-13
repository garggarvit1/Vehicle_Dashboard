import pandas as pd

def load_data(path):
    df=pd.read_csv(path,parse_dates=['date']);
    return df;

def calculate_growth(df):
    df["year"]=df["date"].dt.year
    df["quarter"]=df["date"].dt.to_period("Q").astype(str)

    yoy=df.groupby(["year","vehicle_type","manufacturer"])["registrations"].sum().reset_index()
    yoy["YoY Growth %"] = yoy.groupby(["vehicle_type","manufacturer"])["registrations"].pct_change()*100

    qoq = df.groupby(["quarter", "vehicle_type", "manufacturer"])["registrations"].sum().reset_index()
    qoq["QoQ Growth %"] = qoq.groupby(["vehicle_type", "manufacturer"])["registrations"].pct_change() * 100

    return yoy,qoq;
