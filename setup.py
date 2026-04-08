from setuptools import setup, find_packages

setup(
    name="rfq-ai-system",
    version="0.1.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "numpy",
        "pandas",
        "scikit-learn",
        "tensorflow",
        "transformers",
        "torch",
        "fastapi",
        "uvicorn",
        "pydantic",
        "spacy",
        "nltk",
        "openai",
        "langchain",
        "faiss-cpu",
        "streamlit",
    ],
    extras_require={
        "dev": ["pytest", "jupyter"],
    },
)