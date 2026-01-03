from diagrams import Diagram, Cluster, Edge
from diagrams.generic.storage import Storage
from diagrams.programming.language import Python
from diagrams.onprem.database import Cassandra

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
    "label": "<<B>RAG Pipeline Architecture</B>>",
    "fontname": "Arial"
}

with Diagram(
    "", 
    show=False, 
    direction="LR",
    filename="docs/phase3_rag",
    graph_attr=graph_attr,
    outformat="png"
):
    
    with Cluster("Documents", graph_attr={"bgcolor": "#E3F2FD"}):
        docs = Storage("Engineering\nDocs\n(.txt, .pdf)")
    
    with Cluster("Processing", graph_attr={"bgcolor": "#FFF9C4"}):
        process = Python("Chunk Text\nGenerate\nEmbeddings\n(384-dim)")
    
    with Cluster("Vector Store", graph_attr={"bgcolor": "#E8F5E9"}):
        vector = Cassandra("FAISS\nIndex")
    
    with Cluster("Query", graph_attr={"bgcolor": "#F3E5F5"}):
        query = Python("Semantic\nSearch\n(top-k=2)")
    
    docs >> Edge(label="  Ingest  ") >> process
    process >> Edge(label="  Store  ") >> vector
    vector >> Edge(label="  Retrieve  ") >> query

print("✅ Created: docs/phase3_rag.png")