import pytest
from src.agent import NeuralSQLAgent

def test_agent_generation():
    agent = NeuralSQLAgent({})
    sql = agent.generate_sql("Find active users")
    safe_sql = agent.validate_and_heal(sql)
    assert "SELECT" in safe_sql

def test_security_guardrail():
    agent = NeuralSQLAgent({})
    with pytest.raises(ValueError):
        agent.validate_and_heal("DROP TABLE users;")
