from fastapi import APIRouter
from services.graph_service import neo4j_service

router = APIRouter()

@router.post("/query")
def query_l2o(data: dict):
    user_query = data.get("query")

    cypher = """
    MATCH (l:L2O)
    RETURN l.name AS name, l.description AS description
    """

    result = neo4j_service.run_query(cypher)

    if result:
        return {
            "answer": result[0]["description"]
        }

    return {"answer": "No knowledge found in graph."}
