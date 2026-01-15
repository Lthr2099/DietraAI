from fastapi import APIRouter
from services.graph_builder import build_knowledge_graph

router = APIRouter(prefix="/graph", tags=["Graph"])


@router.get("/")
def get_graph():
    graph = build_knowledge_graph()
    return {
        "nodes_count": len(graph["nodes"]),
        "edges_count": len(graph["edges"]),
        "graph": graph
    }
