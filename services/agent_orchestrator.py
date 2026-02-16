from app.services.vector_service import VectorService
from app.services.graph_service import GraphService

class AgentOrchestrator:
    def __init__(self, vector_service, graph_service):
        self.vector_service = vector_service
        self.graph_service = graph_service

    def handle_query(self, query: str, context_id: str = None):

        vector_results = self.vector_service.search(query)

        graph_context = None
        if context_id:
            graph_context = self.graph_service.get_customer_risk(context_id)

        response = {
            "vector_context": vector_results,
            "graph_context": graph_context,
            "final_answer": self.generate_response(query, vector_results, graph_context)
        }

        return response

    def generate_response(self, query, vector_data, graph_data):
        return f"Generated secure response based on hybrid retrieval."
