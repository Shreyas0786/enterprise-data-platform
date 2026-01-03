from diagrams import Diagram, Cluster, Edge
from diagrams.generic.database import SQL
from diagrams.programming.language import Python
from diagrams.onprem.analytics import Tableau

graph_attr = {
    "fontsize": "20",
    "bgcolor": "white",
    "pad": "1.5",
    "splines": "ortho",
    "nodesep": "1.5",
    "ranksep": "2.0",
    "dpi": "150",
    "labelloc": "t",
    "labeljust": "c",
    "label": "<<B>Data Warehouse Architecture</B>>",
    "fontname": "Arial"
}

with Diagram(
    "", 
    show=False, 
    direction="LR",
    filename="docs/phase1_final",
    graph_attr=graph_attr,
    outformat="png"
):
    
    with Cluster("Source", graph_attr={"bgcolor": "#E3F2FD"}):
        mes = SQL("MES\nDatabase")
    
    with Cluster("ETL Pipeline", graph_attr={"bgcolor": "#FFF9C4"}):
        etl = Python("Extract\nTransform\nLoad\nValidate")
    
    with Cluster("Data Warehouse", graph_attr={"bgcolor": "#E8F5E9"}):
        with Cluster("Star Schema"):
            dims = SQL("Dimensions")
            fact = SQL("fact_production")
            dims >> Edge(style="dashed", label="FK", labeldistance="2.5", labelangle="0") >> fact
    
    with Cluster("Analytics", graph_attr={"bgcolor": "#F3E5F5"}):
        query = Tableau("SQL\nQueries")
    
    mes >> Edge(label="Read", labeldistance="5", labelangle="-10") >> etl
    etl >> Edge(label="Load", labeldistance="5", labelangle="-10") >> dims
    fact >> Edge(label="Analyze", labeldistance="5", labelangle="-10") >> query

print("✅ Created: docs/phase1_final.png")