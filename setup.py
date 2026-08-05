from setuptools import setup, find_packages

setup(
    name="ai-guardrail",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "pydantic>=2.6.0",
    ],
    author="AIGuardrailTeam",
    description="Lightweight Prompt Injection & Guardrail Security Module for LLMs",
    python_requires=">=3.9",
)
