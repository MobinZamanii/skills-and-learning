# Roadmap: contents of the twelve notebooks

## Part I — Foundations

**01 — Introduction to Deep Learning and Keras.** AI, machine learning and deep learning; biological and artificial neurons; layers, weights, bias; shallow vs deep networks; Keras 3 and its backends; installation; a first model.

**02 — Mathematical Foundations of Neural Networks.** Vectors, matrices, tensors, matrix multiplication, linear transformations; sigmoid, tanh, ReLU, softmax; loss functions; derivatives, the chain rule, gradient descent, the idea of backpropagation; a numerical neuron example.

**03 — Keras Fundamentals and Model Building.** Tensors and `keras.ops`; layers; Sequential and Functional APIs; a multi-input model; a custom layer; `compile`, `fit`, `evaluate`, `predict`; optimizers, metrics, callbacks and checkpoints; stratified splitting and a `Normalization` layer fitted on training data only (leakage).

## Part II — Models on biological tabular data

**04 — Neural Network Classification with Biological Data (Yeast).** Multiclass classification as estimating P(y=k | x); softmax (Jacobian, stability); cross-entropy as maximum likelihood and KL divergence; the gradient p − y and a full backpropagation gradient check; one-hot vs integer targets; a 986-parameter MLP; class imbalance and class weights; confusion matrix, macro-F1, MCC; bootstrap intervals; error analysis.

**05 — Neural Network Regression with Biological Data (Abalone).** Regression vs classification; the conditional mean (MSE) vs the median (MAE), Gaussian vs Laplace noise; Huber loss and robust location; the normal equation; `Dense(1)` = linear regression; conditioning and feature scaling; bias–variance and capacity sweeps; residual diagnostics, regression to the mean; bootstrap and split-conformal intervals.

**06 — Optimization and Regularization (Yeast and gene expression).** Epochs, batches, iterations; unbiased mini-batch gradient and its variance; learning-rate stability and schedules; SGD, momentum, RMSprop, Adam from scratch (checked against Keras); L2 (ridge, filter factors) and L1 (soft-thresholding); Dropout as an adaptive L2 penalty; batch normalization; early stopping ≈ ridge; multi-seed ablations; the p ≫ n regime and sample-size curves.

**07 — Model Evaluation and Generalization (gene expression).** What an evaluation estimates; Wilson and Clopper–Pearson intervals; stratification; data leakage (√(2 ln p)); PPV and prevalence; ROC, AUC = P(S⁺ > S⁻), precision–recall; cost-based thresholds and calibration; cross-validation, nested CV, the winner's curse; McNemar, corrected resampled t-test, permutation tests; a pilot-cohort experiment that measures the evaluation methods themselves.

## Part III — Architectures

**08 — CNNs for Biological Image Classification (Oxford 102 Flowers).** Images as tensors; why not an MLP; convolution definition, output size, parameters, MACs; from-scratch convolution and pooling checked against Keras; translation equivariance; backprop through a convolution with a gradient check; receptive field; MLP vs two CNNs; learned filters, feature maps, occlusion sensitivity; top-1/top-5 accuracy with intervals; per-class analysis.

**09 — Transfer Learning and Data Augmentation (Oxford 102 Flowers).** Interpolation and aliasing; vicinal risk; affine maps and a NumPy warp; input noise = L2; augmentation layers; MobileNetV2 frozen features, ridge and softmax probes; fine-tuning rules (head first, top layers, BatchNorm frozen); test-time augmentation; paired comparison; data-efficiency curves; contamination and other caveats.

**10 — Deep Learning for DNA Sequence Classification (Splice-junction).** Splicing biology; one-hot and soft one-hot DNA; position frequency matrices, sequence logos, information content; PWM = naive Bayes; PWM scan = 1D convolution (exact); Conv1D math, backward pass, global max pooling vs Flatten; ensembles; random vs gene-grouped splits; learned filters; in-silico mutagenesis.

## Part IV — Representation learning and the capstone

**11 — Autoencoders for Biological Data (gene expression).** Eckart–Young; linear autoencoder = PCA (gradient descent, principal angles, non-uniqueness); reconstruction loss as likelihood; denoising autoencoders and Tweedie's formula; ELBO, KL and the reparameterization trick; AE vs PCA vs DAE across bottleneck sizes; latent-space evaluation (kNN, ridge, k-means, ARI); denoising; novelty detection and its leakage trap.

**12 — End-to-End Deep Learning Project in Bioinformatics (Breast Cancer Wisconsin, Diagnostic).** Review of the whole path; research question and a cost-based decision rule; validity checks, EDA, preprocessing decisions; logistic regression by Newton's method; proper scoring rules; Platt calibration; random search; repeated CV with paired tests; an MLP ensemble; test-set evaluation; decision curves; uncertainty and referral; permutation importance; learning curves; limitations; reporting checklist; model card and saved pipeline.
