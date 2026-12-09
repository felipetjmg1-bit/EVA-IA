from types import SimpleNamespace

import pytest

import upload_model_card


def test_model_card_contains_scope_and_limitations():
    card = upload_model_card.build_model_card()
    assert card.startswith("---")
    assert "# EVA-IA" in card
    assert "nenhum valor de desempenho" in card


def test_load_settings_requires_token(monkeypatch):
    monkeypatch.delenv("HUGGINGFACE_TOKEN", raising=False)
    monkeypatch.setenv("HF_REPO_ID", "owner/model")
    with pytest.raises(ValueError, match="HUGGINGFACE_TOKEN"):
        upload_model_card.load_settings()


def test_load_settings_requires_valid_repo_id(monkeypatch):
    monkeypatch.setenv("HUGGINGFACE_TOKEN", "test-token")
    monkeypatch.setenv("HF_REPO_ID", "invalid-id")
    with pytest.raises(ValueError, match="HF_REPO_ID"):
        upload_model_card.load_settings()


def test_publish_model_card_creates_private_repo_and_uploads(monkeypatch):
    calls = {}

    class FakeApi:
        def __init__(self, token):
            calls["token"] = token

        def create_repo(self, **kwargs):
            calls["create_repo"] = kwargs

        def repo_info(self, **kwargs):
            return SimpleNamespace(private=True)

        def upload_file(self, **kwargs):
            calls["upload_file"] = kwargs
            return SimpleNamespace(commit_url="https://huggingface.co/commit/test")

    monkeypatch.setattr(upload_model_card, "HfApi", FakeApi)
    result = upload_model_card.publish_model_card("fake-token", "owner/model")

    assert result == "https://huggingface.co/commit/test"
    assert calls["token"] == "fake-token"
    assert calls["create_repo"]["private"] is True
    assert calls["upload_file"]["path_in_repo"] == "README.md"
    assert b"# EVA-IA" in calls["upload_file"]["path_or_fileobj"]


def test_publish_refuses_public_repository(monkeypatch):
    class FakeApi:
        def __init__(self, token):
            pass

        def create_repo(self, **kwargs):
            pass

        def repo_info(self, **kwargs):
            return SimpleNamespace(private=False)

    monkeypatch.setattr(upload_model_card, "HfApi", FakeApi)
    with pytest.raises(ValueError, match="não é privado"):
        upload_model_card.publish_model_card("fake-token", "owner/model")
