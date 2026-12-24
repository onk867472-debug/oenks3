"""Awesome LLM Apps — Single-File Working Starter Agent."""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from dataclasses import dataclass, field


@dataclass
class AgentConfig:
    provider: str
    model: str
    api_key: str | None


def load_config() -> AgentConfig:
    provider = os.getenv("LLM_PROVIDER", "gemini").strip().lower()
    default_models = {
        "gemini": "gemini-2.5-flash",
        "openai": "gpt-4o-mini",
        "anthropic": "claude-3-5-sonnet-latest",
    }
    model = os.getenv("MODEL_NAME", default_models.get(provider, "gemini-2.5-flash")).strip()
    key_env_map = {
        "gemini": "GEMINI_API_KEY",
        "openai": "OPENAI_API_KEY",
        "anthropic": "ANTHROPIC_API_KEY",
    }
    api_key = os.getenv(key_env_map.get(provider, ""), "").strip() or None
    return AgentConfig(provider=provider, model=model, api_key=api_key)


def _post_json(url: str, payload: dict, headers: dict[str, str], timeout: int = 30) -> dict:
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def call_llm(prompt: str, config: AgentConfig) -> str:
    if not prompt.strip():
        raise ValueError("Prompt tidak boleh kosong.")

    if not config.api_key:
        return (
            f"[Mode Simulasi | {config.provider}:{config.model}] "
            f"API key belum diatur. Pesan diterima ({len(prompt)} karakter): {prompt}"
        )

    if config.provider == "gemini":
        url = (
            f"https://generativelanguage.googleapis.com/v1beta/models/"
            f"{config.model}:generateContent?key={config.api_key}"
        )
        payload = {"contents": [{"parts": [{"text": prompt}]}]}
        body = _post_json(url, payload, {"Content-Type": "application/json"})
        return body["candidates"][0]["content"]["parts"][0]["text"]

    if config.provider == "openai":
        url = "https://api.openai.com/v1/chat/completions"
        payload = {
            "model": config.model,
            "messages": [{"role": "user", "content": prompt}],
        }
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {config.api_key}",
        }
        body = _post_json(url, payload, headers)
        return body["choices"][0]["message"]["content"]

    if config.provider == "anthropic":
        url = "https://api.anthropic.com/v1/messages"
        payload = {
            "model": config.model,
            "max_tokens": 1024,
            "messages": [{"role": "user", "content": prompt}],
        }
        headers = {
            "Content-Type": "application/json",
            "x-api-key": config.api_key,
            "anthropic-version": "2023-06-01",
        }
        body = _post_json(url, payload, headers)
        return body["content"][0]["text"]

    raise ValueError(f"Provider tidak dikenal: {config.provider}")


@dataclass
class AgentOrchestrator:
    config: AgentConfig = field(default_factory=load_config)
    history: list[dict[str, str]] = field(default_factory=list)

    def run(self, user_input: str) -> str:
        self.history.append({"role": "user", "content": user_input})
        reply = call_llm(user_input, self.config)
        self.history.append({"role": "assistant", "content": reply})
        return reply


def self_test() -> int:
    cfg = AgentConfig(provider="gemini", model="gemini-2.5-flash", api_key=None)
    agent = AgentOrchestrator(config=cfg)
    result = agent.run("Halo, uji self-test.")
    assert "Mode Simulasi" in result, f"Hasil tak terduga: {result}"
    assert len(agent.history) == 2
    print("SELF-TEST OK:", result)
    return 0


def main() -> int:
    if "--self-test" in sys.argv:
        return self_test()

    agent = AgentOrchestrator()
    print("=== Awesome LLM Apps Starter Agent ===")
    print(f"Provider: {agent.config.provider} | Model: {agent.config.model}")
    print("Ketik 'exit' untuk keluar.
")

    while True:
        try:
            user_input = input("Anda: ").strip()
            if user_input.lower() in {"exit", "quit"}:
                print("Selesai.")
                return 0
            if not user_input:
                continue
            print(f"Agent: {agent.run(user_input)}
")
        except (KeyboardInterrupt, EOFError):
            print("
Selesai.")
            return 0
        except (urllib.error.URLError, ValueError, KeyError) as exc:
            print(f"Error: {exc}
")


if __name__ == "__main__":
    raise SystemExit(main())
