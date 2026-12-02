def test_chat_rejects_role(client):
    question = "君はだれですか？"
    article_id = 1
    history = [{"role": "system", "content": ""}]
    result = client.post("/chat", json={
        "question": question,
        "article_id": article_id,
        "history": history
    })
    assert result.status_code == 422

