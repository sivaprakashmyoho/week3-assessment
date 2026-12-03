# Week 3 - Day 2: Embeddings and Semantic Search

## Objective
Understand text embeddings, cosine similarity, semantic search, keyword search, and dimensionality reduction using PCA.

## Technologies Used
- Python
- NumPy
- Pandas
- Sentence Transformers
- Scikit-learn
- Matplotlib
- Jupyter Notebook

## Tasks Completed

### Task 1: Embeddings and Cosine Similarity
- Created six sample sentences.
- Generated sentence embeddings using `all-MiniLM-L6-v2`.
- Implemented cosine similarity using NumPy.
- Generated a 6x6 similarity matrix.
- Identified the most similar sentence pairs.

### Task 2: Semantic Search
- Created 10 HR, IT, and Payroll FAQs.
- Generated FAQ embeddings.
- Implemented semantic search using cosine similarity.
- Implemented keyword-based search.
- Tested three search queries.
- Compared keyword and semantic search results.

### Bonus: PCA Visualization
- Reduced 384-dimensional FAQ embeddings to 2 dimensions using PCA.
- Created a 2D scatter plot of the 10 FAQs.
- Saved the visualization as `faq_pca_visualization.png`.

## Project Files
- `semantic_search.ipynb` - Main notebook containing implementation and outputs.
- `faq_pca_visualization.png` - PCA visualization.

## Conclusion
Successfully implemented semantic search and keyword search using Python. Learned how embeddings represent text meaning and how cosine similarity measures the similarity between sentences. Also explored PCA for reducing high-dimensional embeddings into a 2D visualization.