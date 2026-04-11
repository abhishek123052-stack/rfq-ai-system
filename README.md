# RFQ AI System

This is an AI-powered system for handling Request for Quote (RFQ) processes, incorporating various AI components based on the Senior AI Engineer case study.

## Components

- **Vendor Identity Resolution**: Entity resolution and deduplication for vendor data.
- **Recommendation System**: ML-based recommendation for suppliers or products.
- **Contract Clause Extraction**: NLP for extracting clauses from contracts.
- **Hallucination Handler**: Managing LLM hallucinations with validation and grounding.
- **Multi-Agent System**: Orchestrated agents for complex RFQ workflows.

## Installation

1. Clone the repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Or install as package: `pip install -e .`

## Usage

Run the package entrypoint:

```bash
python src/main.py
```

Run the Streamlit prototype app:

```bash
streamlit run app/main.py
```

Or start the API server:

```bash
uvicorn src.api:app --reload
```

## Web App Prototype

A browser-ready Streamlit prototype has been added under the `app/` folder. It includes:

- `app/main.py` — Streamlit root app
- `app/pages/1_rfq_input.py` — RFQ description input
- `app/pages/2_vendor_upload.py` — document upload workflow
- `app/pages/3_extraction.py` — structured extraction stage
- `app/pages/4_analysis.py` — technical/commercial analysis
- `app/pages/5_recommendation.py` — next-step recommendation

To deploy on Streamlit Community Cloud, link this repository and use the `streamlit run app/main.py` command.

## Project Structure

- `src/`: Source code
  - `vendor_resolution/`: Vendor deduplication logic
  - `recommender/`: Recommendation algorithms
  - `contract_extraction/`: Document processing and extraction
  - `hallucination_handler/`: LLM validation layers
  - `multi_agent/`: Agent orchestration
- `tests/`: Unit and integration tests
- `data/`: Sample data and datasets
  - `data/sample_rfq_description.txt` — example RFQ input text
  - `data/sample_vendor_proposal.txt` — sample vendor proposal document
  - `data/sample_vendor_list.csv` — example vendor identity data
  - `data/sample_recommender_interactions.csv` — example recommendation interaction dataset
  - `data/sample_vendor_responses/` — sample vendor response documents for upload testing
- `models/`: Trained models and checkpoints
- `scripts/`: Utility scripts

## Development

Run tests: `pytest`

## License

[Add license here]