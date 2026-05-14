from app.agent.memory import memory_service


def test_memory_save_and_load():

    session_id = "memory-test"

    memory_service.save_message(
        session_id=session_id,
        role="user",
        message="hello",
    )

    messages = memory_service.get_recent_messages(
        session_id=session_id
    )

    assert len(messages) > 0
    assert messages[-1]["content"] == "hello"