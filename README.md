# AI Engineering

A collection of hands-on machine learning and AI projects, built step by step as I work toward an AI Engineer role. Each project is self-contained and documented.

## Projects

| Project | Description | Status |
|---|---|---|
| [Spam Classifier](projects/spam-classifier/) | Random Forest + TF-IDF model that classifies SMS messages as spam or ham (98% accuracy), served through a FastAPI endpoint | Complete |
| [Image Classifier](projects/image-classifier/) | Handwritten digit recognition on MNIST, comparing a fully connected network (96.25%), a CNN (99.19%), and transfer learning with ResNet18 (77.5%) | Complete |
| [Housing Price Predictor](projects/housing-price-predictor/) | Linear Regression vs Random Forest on California Housing (R² 0.58 vs 0.80), with cross-validation and tuning | Complete |
| [RAG Chatbot](projects/rag-chatbot/) | LLM chatbot using the Gemini API with multi-turn conversation and prompt engineering | In progress |

## Key Results

- **Traditional ML:** Random Forest outperformed Linear Regression on housing prices by 0.22 R²
- **Deep learning:** A CNN reached 99.19% on MNIST, beating a fully connected network by about 3 points
- **Transfer learning:** A pretrained ResNet18 underperformed a CNN trained from scratch on MNIST, a domain mismatch between ImageNet photos and handwritten digits
- **Model deployment:** The spam classifier is served as a REST API with FastAPI

## Tech Stack

- **Languages:** Python
- **ML:** scikit-learn, pandas, NumPy
- **Deep learning:** PyTorch, torchvision
- **LLMs:** Google Gemini API, python-dotenv
- **Serving:** FastAPI, Uvicorn

## Repository Structure

```
ai-engineering/
├── projects/
│   ├── spam-classifier/
│   ├── image-classifier/
│   ├── housing-price-predictor/
│   └── rag-chatbot/
├── .gitignore
└── README.md
```

## Setup

```bash
pip3 install -r requirements.txt
```

Each project has its own README with run instructions.

## Roadmap

- [x] ML fundamentals: regression, classification, evaluation
- [x] Deep learning: neural networks, CNNs, transfer learning
- [ ] LLMs: prompt engineering, retrieval-augmented generation (RAG)
- [ ] MLOps: model deployment, monitoring, pipelines

## About

Built by Emmanuel (THOBAD.js), AI/ML Software & Security Engineer based in Lagos, Nigeria.
