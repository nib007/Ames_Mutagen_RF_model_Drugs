README: Predicting Mutagenicity of FDA-Registered Chemicals
Overview
This project focuses on predicting mutagenicity of FDA-registered chemicals using machine learning models and Ames test data. The dataset includes:
* 2162 registered chemicals (as of Oct 1, 2024)
* 6500 substances used for training and validation
* Prediction scores range from 0 to 1, with 49 substances scoring ? 0.8 for mutagenicity.
These high-scoring substances belong to chemical groups:
* ROS generating
* DNA damage (including DNA chelating)
* Methylating (including alkylating)
Methods
Dimensionality Reduction
* t-SNE: Useful for visualization but distances in plots lack quantitative meaning; sensitive to parameter choices.
* UMAP: Alternative for manifold approximation and projection.
Clustering
* Hierarchical clustering
* k-means clustering: Requires predefined cluster count; sensitive to outliers; works well on large datasets.
Molecular Representation
* Bit fingerprints: Binary representation of molecular features (e.g., CH3XCH2OH ? C O OH N = 1110)
* Morgan ECFP6 fingerprint: Each molecule has 1024 bits (used here).
* SMILES: Shorthand notation for molecular structures.
Machine Learning Algorithms
* KNN (k-nearest neighbors)
* Random Forest: Handles large datasets; beware of overfitting (used here).
* SVM (Support Vector Machines): Uses kernel functions for higher-dimensional separation.
* Ensemble Modeling: Combines multiple models for improved performance.
Drug-Likeness
* Lipinski’s Rule of Five: Predicts druggability based on MW, XLogP, NHBD, NHBA.
Performance Metrics
* Confusion Matrix
* ROC Curve / AUROC: AUC > 0.5 indicates predictive power.
* Accuracy: (TP + TN) / (TP + TN + FP + FN)
* F1 Score: 2 * (precision * recall) / (precision + recall)
* NPV, PPV, Sensitivity, Specificity: Report last 2 of these four.
Key Considerations
* Applicability Domain: Ensure predictions are within the model’s domain.
* Avoid Overfitting: Especially with Random Forest and SVM.
* Efficacy & Toxicity: Major challenges in pharma development.
Tools & Resources
* predGUI: https://predgui.serve.scilifelab.se/
* Data Reference: ## Dataset ref:Kazius, J., et al. (2005). "Derivation and Validation of Toxicophores for Mutagenicity Prediction." Journal of Medicinal Chemistry 48(1): 312-320.  https://doi.org/10.1021/ci900161g
Result:

