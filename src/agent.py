import re

class NeuralSQLAgent:
    def __init__(self, schema_metadata):
        self.schema_metadata = schema_metadata

    def generate_sql(self, natural_query: str) -> str:
        # Simulated LLM text-to-SQL generation
        if "revenue" in natural_query.lower():
            return "SELECT SUM(amount) FROM transactions WHERE status = 'completed';"
        elif "user" in natural_query.lower():
            return "SELECT id, email, created_at FROM users ORDER BY created_at DESC LIMIT 10;"
        return "SELECT * FROM metrics LIMIT 5;"

    def validate_and_heal(self, sql_query: str) -> str:
        # Basic security guardrail
        clean_sql = sql_query.strip()
        if re.search(r"\b(DROP|DELETE|TRUNCATE|ALTER|UPDATE)\b", clean_sql, re.IGNORECASE):
            raise ValueError("Unsafe SQL operation detected by security guardrail.")
        return clean_sql

if __name__ == "__main__":
    agent = NeuralSQLAgent({"tables": ["users", "transactions"]})
    sql = agent.generate_sql("Show me total revenue")
    print("Generated SQL:", agent.validate_and_heal(sql))
