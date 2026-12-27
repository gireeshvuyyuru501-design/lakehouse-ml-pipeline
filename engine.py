import math, random, statistics, hashlib, json, sqlite3, tempfile, pathlib, collections, time, heapq, re, itertools, hmac
from statistics import mean, median

def result(metrics, chart, points, columns, rows, note):
    return dict(metrics=metrics, chart=chart, points=points, columns=columns, rows=rows, note=note)
def pct(x): return f'{100*x:.1f}%'
def f(x): return f'{x:.3f}'
def mae(a,b): return mean(abs(x-y) for x,y in zip(a,b))
def accuracy(a,b): return mean(x==y for x,y in zip(a,b))
def sigmoid(x): return 1/(1+math.exp(-max(-30,min(30,x))))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def percentile(a,q): return sorted(a)[min(len(a)-1,max(0,math.ceil(q*len(a))-1))]

def run(s):
    r=random.Random(165);data=[]
    for i in range(100):
        data.append((i,i%5,round(r.uniform(4,80),2)))
        if i%(9-s)==0:data.append(data[-1])
    data.extend([(100,1,-1),(101,2,None)]);conn=sqlite3.connect(':memory:');conn.execute('create table bronze(id integer, segment integer, value real)');conn.executemany('insert into bronze values(?,?,?)',data);conn.execute('create table silver as select distinct id,segment,value from bronze where value>=0');rows=conn.execute('select segment,count(*),round(avg(value),2),round(sum(value),2) from silver group by segment').fetchall();n=conn.execute('select count(*) from silver').fetchone()[0];conn.close();assert n==100
    return result([('Bronze records',str(len(data)),'Synthetic ingestion'),('Silver records',str(n),'Validity + deduplication'),('Removed',str(len(data)-n),'Duplicate or invalid rows'),('Gold segments',str(len(rows)),'SQL aggregation')],('Segment values','Average','Total'),[(str(a),c,d) for a,b,c,d in rows],['Segment','Rows','Mean','Sum'],rows,'SQLite medallion-style pipeline; in-memory demo, not a lakehouse, Polars or Delta Lake.')
