from fastapi.testclient import TestClient  # Test FastAPI without starting Uvicorn
from app.main import app
from unittest.mock import patch
from langchain_core.messages import AIMessage

client = TestClient(app)

def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_chat_rejects_empty_message():
    response = client.post("/chat",json={"message": "", "thread_id": "pytest-test-001"},)
    assert response.status_code == 422  # Pydantic validation rejects empty text

def test_chat_rejects_missing_thread_id():
    response = client.post("/chat",json={"message": "Hello"},)
    assert response.status_code == 422  # Required field is missing

def test_chat_success():
    # Mock the agent so no real LLM or tools are executed
    mock_result = {"messages": [AIMessage(content="BlueOrbit offers APIGateway.")]}

    with patch("app.api.routes.chat.run_agent", return_value=mock_result) as mock_agent:
        response = client.post("/chat",
            json={"message": "Which company offers APIGateway?","thread_id": "pytest-test-002",},)

    assert response.status_code == 200
    assert response.json()["answer"] == "BlueOrbit offers APIGateway."
    assert response.json()["thread_id"] == "pytest-test-002"

    # Verify that the API passed the correct thread ID to the agent
    mock_agent.assert_called_once()
    assert mock_agent.call_args.kwargs["thread_id"] == "pytest-test-002"
