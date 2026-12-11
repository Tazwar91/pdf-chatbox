## [0] text | p.1 | MachineLearning Essentials | 

Theory, Algorithms, and Practice
A compact first course covering the mathematics, the core algorithms, and the working habits of modern machine learning.
Niduslab Learning Series
First Edition · 2026

## [1] text | p.2 | Preface | 

Machine learning is the discipline of building programs whose behaviour is shaped by data rather than written out rule by rule. In little more than a decade it has moved from research laboratories into search engines, medical imaging, fraud detection, translation and almost every field that handles data at scale. As a result, many students, managers and practitioners now need a clear and precise understanding of the subject—what each method does, why it works, and when it is likely to fail.

## [2] text | p.2 | Preface | 

This book is written to provide that understanding with a minimum of mathematics. Every important idea is introduced through a carefully worded, numbered definition , so that the vocabulary of the field is stated exactly and can be looked up quickly. Each chapter then builds on these definitions with explanation, figures that show the geometry of the methods, tables that compare alternatives side by side, worked examples drawn from realistic situations, and boxed Key Ideas . A small number of essential formulas are included where they genuinely aid understanding; all other ideas are expressed in words.

## [3] text | p.2 | Preface | 

How to read this book. Chapter 1 introduces the vocabulary and the overall workflow. Chapter 2 covers the core ideas from data representation, probability and optimisation. Chapters 3–4 develop linear models for regression and classification, the foundation for much of what follows. Chapter 5 explains how to evaluate and compare models honestly. Chapters 6–8 cover the main families of supervised learners: nearest neighbours and Naïve Bayes; trees, ensembles and support vector machines; and neural networks. Chapter 9 turns to unsupervised learning. The appendix offers an algorithm selection guide, a project checklist and notes on responsible practice.
Prerequisites. None beyond school-level arithmetic and curiosity. Readers who later want the full mathematical treatment will find suggestions in the appendix.
Niduslab, December 2026

## [4] text | p.3 | Contents | 

1 What Is Machine Learning? 1 1.1 Defining Machine Learning . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 1.2 Data, Features and Targets . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 1.3 Types of Learning . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 2 1.4 Learning and Generalisation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3 1.5 The Machine Learning Workflow . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3 1.6 Parameters and Hyperparameters . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4 Exercises . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 5

## [5] text | p.3 | Contents | 

2 Foundations: Data, Probability and Optimisation 6 2.1 Representing Data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6 2.2 Probability and Uncertainty . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7 2.3 Optimisation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8 Exercises . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 10

## [6] text | p.3 | Contents | 

3 Linear Models for Regression 11 3.1 The Linear Model . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 11 3.2 Fitting by Least Squares . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 11 3.3 Flexibility, Underfitting and Overfitting . . . . . . . . . . . . . . . . . . . . . . . . . . . . 12 3.4 The Bias–Variance Trade-off . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13 3.5 Regularisation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13 3.6 Measuring Regression Quality . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 14 Exercises . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 15

## [7] text | p.3 | Contents | 

4 Linear Models for Classification 16 4.1 Logistic Regression . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 16 4.2 Training a Classifier . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 17 4.3 More Than Two Classes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 17 4.4 Generative and Discriminative Approaches . . . . . . . . . . . . . . . . . . . . . . . . . . 18 Exercises . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 19

## [8] text | p.3 | Contents | 

5 Model Evaluation and Selection 20 5.1 Splitting the Data . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 20 5.2 Cross-Validation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 20 5.3 Measuring Classification Performance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 21 5.4 Choosing Hyperparameters . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 22 5.5 Diagnosing Problems . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23 Exercises . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 24

## [9] text | p.3 | Contents | 

6 Nearest Neighbours and Naïve Bayes 25 6.1 k-Nearest Neighbours . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 25 6.2 Naïve Bayes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 26 Exercises . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 28
7 Trees, Ensembles and Support Vector Machines 29 7.1 Decision Trees . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 29 7.2 Ensemble Methods . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 30 7.3 Support Vector Machines . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 31 Exercises . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 33

## [10] text | p.4 | Contents | 

8 Neural Networks 34 8.1 From Neurons to Networks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 34 8.2 Activation Functions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 35 8.3 How Networks Learn . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 36 8.4 Training Networks Well . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 36 8.5 Specialised Architectures . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 37 Exercises . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 38

## [11] text | p.4 | Contents | 

9 Unsupervised Learning 39 9.1 Clustering . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 39 9.2 Gaussian Mixture Models . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 40 9.3 Dimensionality Reduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 40 Exercises . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 42
A Practical Guide and Further Reading 43 A.1 Algorithm Selection Guide . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 43 A.2 Project Checklist . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 43 A.3 Responsible Machine Learning . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 44 A.4 Further Reading . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 44

## [12] text | p.5 | 1 What Is Machine Learning? | 

Imagine being asked to write a program that decides whether an incoming e-mail is spam. A first attempt might list suspicious words and flag any message that contains them. The list soon grows unmanageable, spammers change their vocabulary, and genuine messages are caught by mistake. The alternative is to collect thousands of e-mails that people have already marked as spam or not spam, and let an algorithm discover for itself which patterns separate the two groups. That alternative is machine learning.

## [13] text | p.5 | 1.1 Defining Machine Learning | 

Definition 1.1.1 (Machine learning) . Machine learning is the field of computer science concerned with algorithms that improve their performance on a task by learning from data, rather than by following decision rules written explicitly by a programmer. A system is said to learn when, for a clearly defined task and a clearly defined measure of success, its measured performance improves as it is given more relevant data.
Model. A model is the learned object that a machine learning algorithm produces: a function, rule set or structure that takes the description of a new case as input and returns a prediction, a score or a decision as output.
Learning algorithm. A learning algorithm is the procedure that constructs a model from data. It specifies which family of models is considered, how the quality of a candidate model is measured, and how the best candidate is searched for.

## [14] text | p.5 | 1.2 Data, Features and Targets | 

Dataset. A dataset is an organised collection of records, called examples or instances , each describing one object or event of interest—one house, one patient, one transaction—in a consistent format.
Feature. A feature (also called an attribute, input variable or predictor) is a single measurable property recorded for every example, such as floor area, age or the number of times a word appears. The full set of features for one example forms its feature vector .
Target. The target (also called the label, output or response) is the quantity the model is asked to predict for each example, such as a house price or the word “spam”. Data in which every example carries a known target are called labelled data .
Data are usually arranged as a table in which each row is one example and each column is one feature, with the target in a final column. Table 1.2.1 shows a small dataset of this kind.

## [15] table | p.6 | 1.2 Data, Features and Targets | Table 1.2.1

Table 1.2.1: A toy housing dataset. Each row is one example; the last column is the target.
| House | Area (m2) | Bedrooms | Age (years) | Distance to centre (km) | Price ($1000) |
|---|---|---|---|---|---|
| 1 | 82 | 2 | 15 | 6.5 | 210 |
| 2 | 120 | 3 | 4 | 9.0 | 345 |
| 3 | 65 | 1 | 32 | 2.1 | 190 |
| 4 | 150 | 4 | 10 | 14.2 | 360 |
| 5 | 98 | 3 | 22 | 4.8 | 268 |

## [16] text | p.6 | 1.2 Data, Features and Targets | 

Numerical and categorical features. A numerical feature takes values on a meaningful numeric scale on which differences and averages make sense, such as weight or temperature. A categorical feature takes one of a fixed set of named values with no natural arithmetic, such as colour or city. An ordinal feature is categorical but has a natural order, such as a satisfaction rating from “poor” to “excellent”.
One-hot encoding. One-hot encoding converts a categorical feature with several possible values into a group of yes/no columns, one per value, in which exactly one column is marked “yes” for each example. It allows algorithms that require numbers to use categorical information without implying a false ordering between categories.

## [17] text | p.6 | 1.3 Types of Learning | 

Learning problems are classified by the kind of feedback the algorithm receives during training.
Definition 1.3.1 (Supervised learning) . Supervised learning is learning from labelled data: the algorithm sees examples together with their correct targets and learns a mapping from features to targets that can be applied to new, unlabelled cases.
Regression and classification. A supervised problem is a regression problem when the target is a continuous quantity, such as a price, a temperature or a waiting time. It is a classification problem when the target is one of a fixed set of categories, such as “spam / not spam” or the digit shown in an image. Classification with exactly two categories is called binary ; with more than two, multiclass .

## [18] text | p.6 | 1.3 Types of Learning | 

Definition 1.3.2 (Unsupervised learning) . Unsupervised learning is learning from data that carry no targets. The algorithm searches for structure on its own—groups of similar examples, simpler descriptions of the data, or unusual cases that do not fit the general pattern.
Definition 1.3.3 (Reinforcement learning) . Reinforcement learning is learning by interaction. An agent takes actions in an environment , receives numerical rewards or penalties as consequences, and gradually learns a strategy, called a policy , that maximises its total reward over time. It is never told the correct action directly.
Self-supervised learning. Self-supervised learning creates training targets automatically from the structure of unlabelled data—for example, hiding a word in a sentence and asking the

## [19] text | p.7 | 1.3 Types of Learning | 

model to predict it—so that a model can learn useful general-purpose representations without human labelling.

## [20] table | p.7 | 1.3 Types of Learning | Table 1.3.1

Table 1.3.1: The main learning paradigms at a glance.
| Paradigm | Training signal | Typical goal | Example algorithms |
|---|---|---|---|
| Supervised | Inputs with correct labels | Predict labels for new cases | Linear and logistic regression, trees, SVM, neural networks |
| Unsupervised | Inputs only | Discover hidden structure | k-means, Gaussian mixtures, PCA |
| Reinforcement | Rewards from actions | Maximise long-term reward | Q-learning, policy-gradient methods |
| Self-supervised | Labels derived from the data itself | Learn reusable representations | Masked-word prediction, contrastive learning |

## [21] text | p.7 | 1.4 Learning and Generalisation | 

Training. Training (or fitting ) is the process of running a learning algorithm on data so that the model’s internal settings are adjusted to make its predictions agree as closely as possible with the known targets.
Loss function. A loss function is a rule that assigns a non-negative penalty to each prediction according to how far it is from the true target. It is zero for a perfect prediction and grows as the prediction becomes worse. Training seeks the model with the smallest average loss.
Hypothesis space. The hypothesis space is the complete set of candidate models a learning algorithm is allowed to choose from—for instance, all straight lines, or all decision trees up to a given depth. Its richness determines what patterns the algorithm is capable of representing.

## [22] text | p.7 | 1.4 Learning and Generalisation | 

Definition 1.4.1 (Generalisation) . Generalisation is a model’s ability to perform well on new data drawn from the same source as the training data but not seen during training. The difference between a model’s performance on its training data and on new data is called the generalisation gap .
The central difficulty of the subject is that a model can always be made to fit its training data more closely—in the extreme, by simply memorising it—without becoming any better on new cases. Most of the ideas in this book are ways of managing that tension.
Key Idea The goal of machine learning is not to fit the training data, but to generalise —to perform well on data the model has never seen. Every design choice should be judged by its effect on unseen data.

## [23] text | p.7 | 1.5 The Machine Learning Workflow | 

Machine learning pipeline. A pipeline is the ordered sequence of steps that turns raw data into a working prediction system: collecting and cleaning data, transforming features, training a model, evaluating it, and deploying it. Every step that learns anything from data is part of the model and must be fitted on training data only.

## [24] text | p.8 | 1.5 The Machine Learning Workflow | 

Real projects follow a fairly standard loop, shown in Figure 1.5.1. In practice, most of the effort goes into understanding the problem and preparing the data.

## [25] figure | p.8 | 1.5 The Machine Learning Workflow | Figure 1.5.1

Figure 1.5.1: The iterative machine learning workflow. The test set is used only once, after all tuning is complete.
Description: Flow diagram of the iterative machine learning workflow with 8 boxes in two rows. Top row, left to right: 'Define problem' -> 'Collect & clean data' -> 'Engineer features' -> 'Train model'. An arrow goes down from 'Train model' to 'Evaluate on validation set' (bottom-right). Bottom row, right to left: 'Evaluate on validation set' -> 'Tune hyperparameters' -> 'Final test set check' -> 'Deploy & monitor' (highlighted in orange). A curved arrow leads from 'Tune hyperparameters' back up to 'Train model' (the tuning loop). A dashed orange curved arrow labelled 'new data' leads from 'Deploy & monitor' back to 'Collect & clean data'. The test set is used only once, at 'Final test set check', after all tuning is complete.
Text inside figure: Define problem | Collect & clean data | Engineer | Train model | features | new data | Evaluate on validation set Tune hyper- | parameters Final test set check Deploy & | monitor

## [26] text | p.8 | 1.5 The Machine Learning Workflow | 

Feature engineering. Feature engineering is the use of domain knowledge to create, transform or select features so that patterns relevant to the target become easier for a learning algorithm to detect—for example, converting a date of birth into an age, or a timestamp into “day of week”.
Data drift. Data drift is a change, after deployment, in the characteristics of the data a model receives compared with the data it was trained on. Drift can silently degrade accuracy and is the main reason deployed models must be monitored and periodically retrained.

## [27] text | p.8 | 1.6 Parameters and Hyperparameters | 

Parameter. A parameter is an internal setting of a model whose value is learned automatically from the training data, such as the weights of a linear model or the split points of a decision tree.
Definition 1.6.1 (Hyperparameter) . A hyperparameter is a setting chosen by the practitioner before training begins that controls the learning process or the flexibility of the model—for example, the number of neighbours consulted, the depth of a tree or the strength of a penalty. Hyperparameters are chosen by comparing performance on held-out validation data, never on the final test data.
Model capacity. Capacity is the range and complexity of patterns a model is able to represent. A low-capacity model can express only simple relationships; a high-capacity model can express intricate ones but is more prone to memorising noise.
Chapter Summary
• Machine learning builds predictive or descriptive models from data instead of hand-written rules.

## [28] text | p.8 | 1.6 Parameters and Hyperparameters | 

• Machine learning builds predictive or descriptive models from data instead of hand-written rules.
• Data are organised as examples described by features and, for supervised tasks, a target.
• Supervised learning divides into regression (continuous targets) and classification (categories).
• The real objective is good performance on unseen data, not on the training data.

## [29] text | p.9 | 1.6 Parameters and Hyperparameters | 

Exercises
1.1 For each problem, state whether it is regression, classification, clustering or reinforce- ment learning: forecasting tomorrow’s electricity demand; grouping customers by purchase history; recognising handwritten digits; teaching a drone to land.
1.2 Write the one-hot encoding of the colour sequence red, blue, blue, green.
1.3 Explain in your own words why a model with zero training error might still be a poor model.
1.4 Give one example of a parameter and one of a hyperparameter for a model you know.

## [30] text | p.10 | 2 Foundations: Data, Probability and Optimisation | 

Machine learning draws on three older disciplines. Linear algebra supplies the language for storing and transforming data; probability and statistics supply the tools for reasoning about noise and uncertainty; optimisation supplies the methods for finding the best model. This chapter introduces the ideas from each that the rest of the book relies on, explained in words and pictures rather than derivations.

## [31] text | p.10 | 2.1 Representing Data | 

Vector. A vector is an ordered list of numbers. In machine learning, a vector typically holds the feature values of one example; it can also be pictured as a point, or an arrow from the origin, in a space with one axis per feature.
Matrix. A matrix is a rectangular table of numbers arranged in rows and columns. A dataset is naturally stored as a matrix in which each row is one example and each column is one feature; this arrangement is called the data matrix or design matrix .
Dimension. The dimension of a dataset is the number of features used to describe each example. Data with hundreds or thousands of features are called high-dimensional .

## [32] text | p.10 | 2.1 Representing Data | 

Dimension. The dimension of a dataset is the number of features used to describe each example. Data with hundreds or thousands of features are called high-dimensional .
Distance and similarity. A distance is a rule that assigns a non-negative number to every pair of examples, equal to zero only for identical examples and larger for examples that are less alike. The most common is the Euclidean distance , the straight-line distance between two points. A similarity measure works in the opposite direction, giving larger values to more alike examples.
Dot product. The dot product of two vectors of equal length is obtained by multiplying their corresponding entries and adding the results. It is large and positive when the vectors point in similar directions, near zero when they are unrelated (perpendicular), and negative when they point in opposite directions. A linear model’s prediction is the dot product of a weight vector with a feature vector.

## [33] text | p.10 | 2.1 Representing Data | 

Eigenvector and eigenvalue. An eigenvector of a square matrix is a direction that the matrix only stretches or shrinks, without rotating. The stretching factor is the corresponding eigen- value . For the covariance matrix of a dataset, the eigenvectors are the directions along which the data spread out, and the eigenvalues measure how much spread lies in each direction—the basis of principal component analysis (Chapter 9).

## [34] text | p.11 | 2.2 Probability and Uncertainty | 

Probability. A probability is a number between 0 and 1 that expresses how likely an event is: 0 means impossible, 1 means certain. In machine learning, probabilities express a model’s degree of confidence in its predictions.
Random variable and distribution. A random variable is a quantity whose value depends on chance, such as tomorrow’s temperature. Its probability distribution describes which values are possible and how likely each one is. Distributions over a countable set of values are discrete ; those over a continuous range are continuous and are described by a density curve.
Conditional probability. A conditional probability is the probability of one event given that another is known to have occurred—for example, the probability that an e-mail is spam given that it contains the word “prize”. Most predictive models can be understood as estimating a conditional probability of the target given the features.

## [35] formula | p.11 | 2.2 Probability and Uncertainty | 

Independence. Two events are independent if knowing that one has occurred does not change the probability of the other. They are conditionally independent given a third event if they become independent once that third event is known.
Definition 2.2.1 (Bayes’ theorem) . Bayes’ theorem is the rule for updating a belief in light of new evidence. It states that the probability of a hypothesis after seeing evidence (the posterior ) is proportional to the probability of the evidence under that hypothesis (the likelihood ) multiplied by the probability of the hypothesis before seeing the evidence (the prior ): P ( hypothesis | evidence ) = P ( evidence | hypothesis ) × P ( hypothesis ) P ( evidence ) . (2.2.1)

## [36] text | p.11 | 2.2 Probability and Uncertainty | 

Worked Example: A medical test A disease affects 1% of a population. A test detects it in 95% of people who have it, but also wrongly signals it in 5% of people who do not. Out of 10 000 people, about 100 are ill and 95 of them test positive; of the 9 900 healthy people, about 495 also test positive. So of the 590 positive results, only 95—about 16%—are true cases. Even a “95% accurate” test is mostly wrong when the condition is rare, because the prior matters.
Expected value. The expected value (or mean) of a random quantity is its long-run average over many repetitions, with each possible value weighted by its probability.
Variance and standard deviation. Variance measures how widely a random quantity spreads around its mean; it is the average squared distance from the mean. The standard deviation is the square root of the variance and is expressed in the same units as the quantity itself.

## [37] text | p.11 | 2.2 Probability and Uncertainty | 

Covariance and correlation. Covariance measures whether two quantities tend to rise and fall together (positive), move in opposite directions (negative), or show no linear relationship (near zero). Correlation is covariance rescaled to lie between − 1 and + 1, so that the strength of relationships can be compared across different units. A covariance matrix records the covariance of every pair of features.

## [38] text | p.12 | 2.2 Probability and Uncertainty | 

Definition 2.2.2 (Gaussian (normal) distribution) . The Gaussian distribution is the sym- metric, bell-shaped distribution fully described by its mean, which sets the location of the peak, and its standard deviation, which sets its width. In several dimensions its contours are ellipses whose shape is set by the covariance matrix (Figure 2.2.1). It arises naturally whenever many small, independent effects add together.
0.5
0.4
0.3
0.2
0.1
0.0
−6 −4 −2 0 2 4 6 x
−2 0 2 x 1

## [39] figure | p.12 | 2.2 Probability and Uncertainty | Figure 2.2.1

Figure 2.2.1: Left: Gaussian curves with different means and spreads. Right: contours of a two- dimensional Gaussian with strongly correlated features.
Description: Two panels. Left, 'Univariate Gaussian densities': x axis from -6 to 6, y axis (density) from 0.0 to 0.5. Three bell curves: blue mu=0, sigma=1 (peak about 0.4 at x=0); orange mu=0, sigma=2 (wider and lower, peak about 0.2 at x=0); green mu=2, sigma=0.7 (narrow and tallest, peak about 0.57 at x=2). Right, 'Bivariate Gaussian, rho = 0.7': axes x1 (about -3 to 3) and x2 (-3 to 3); filled elliptical contours centred at the origin, tilted along the diagonal from bottom-left to top-right, darkest blue at the centre, showing strongly (positively) correlated features.
Text inside figure: Bivariate Gaussian, ρ = 0.7 | Univariate Gaussian densities | 3 | μ = 0, σ = 1 | μ = 0, σ = 2 | 2 | μ = 2, σ = 0.7 | 1 | 0 | x 2 | −1 | −2 | −3

## [40] text | p.12 | 2.2 Probability and Uncertainty | 

Definition 2.2.3 (Likelihood and maximum likelihood) . The likelihood of a model is the probability it assigns to the data actually observed. Maximum likelihood estimation chooses the model settings that make the observed data most probable. Many standard learn- ing methods, including least-squares regression and logistic regression, are maximum likelihood methods.

## [41] text | p.12 | 2.3 Optimisation | 

Objective function. An objective function (or cost function ) is the single number that a learning algorithm tries to make as small (or as large) as possible—usually the average loss over the training data, sometimes plus a penalty for complexity.
Gradient. The gradient of an objective function is the direction in which the objective increases most steeply, together with the rate of that increase. Moving against the gradient is therefore the fastest local way to reduce the objective. At a minimum the gradient is zero: the surface is flat.
Definition 2.3.1 (Convex function) . A convex objective has the shape of a single bowl: any line drawn between two points on its surface lies on or above the surface. A convex objective has no misleading local dips, so any minimum found is the best possible one. Linear regression, logistic regression and support vector machines all have convex objectives; neural networks do not.

## [42] formula | p.13 | 2.3 Optimisation | 

Local and global minimum. A global minimum is the lowest point of the objective over all possible settings. A local minimum is a point lower than all its immediate neighbours but not necessarily the lowest overall. Non-convex objectives may have many local minima.
Definition 2.3.2 (Gradient descent) . Gradient descent is the iterative method of minimising an objective by repeatedly taking a small step in the direction opposite to the gradient: new weights = old weights − learning rate × gradient. (2.3.1)
Learning rate. The learning rate is the hyperparameter that sets the size of each gradient- descent step. If it is too small, training is slow; if it is too large, the steps overshoot the minimum and training may oscillate or diverge (Figure 2.3.1).
w 2
−3 −2 −1 0 1 2 3 w 1
−3 −2 −1 0 1 2 3 w 1

## [43] figure | p.13 | 2.3 Optimisation | Figure 2.3.1

Figure 2.3.1: Gradient descent on a long, narrow valley. A modest learning rate (left) converges smoothly to the minimum (star); a large one (right) zig-zags across the valley.
Description: Two contour plots of gradient descent on a long, narrow valley (elongated ellipses, narrow along w1, long along w2). Axes w1 and w2 both from -3 to 3. A red star at the origin (0,0) marks the minimum. Both paths start at the upper right near (2.7, 2.4). Left panel, learning rate eta = 0.1: many small orange steps that curve smoothly and converge directly to the star. Right panel, learning rate eta = 0.6: few large steps that zig-zag back and forth across the valley (jumping from right side to left side, e.g. from about (2.7,2.4) to (-2,1) to (1.7,0.4)) before settling near the minimum along w2 = 0.
Text inside figure: Learning rate η = 0.1 | Learning rate η = 0.6 | 3 | 3 | 2 | 2 | 1 | 1 | 0 | 0 | w 2 | −1 | −1 | −2 | −2 | −3 | −3

## [44] text | p.13 | 2.3 Optimisation | 

Stochastic and mini-batch gradient descent. Stochastic gradient descent (SGD) estimates the gradient from a single randomly chosen example instead of the whole dataset, making each step far cheaper. Mini-batch gradient descent uses a small random group of examples—typically tens to hundreds—as a compromise between speed and stability. It is the standard method for training large models.
Momentum and adaptive optimisers. Momentum is a refinement of gradient descent that keeps a running average of recent steps so that progress continues smoothly through flat or noisy regions. Adaptive optimisers , such as Adam, additionally give each parameter its own automatically adjusted step size.

## [45] table | p.13 | 2.3 Optimisation | Table 2.3.1

Table 2.3.1: Optimisation methods compared.
| Method | Cost per step | Stability | Typical use |
|---|---|---|---|
| Batch gradient descent | whole dataset | very smooth | small, convex problems |
| Stochastic (SGD) | one example | noisy | streaming or very large data |
| Mini-batch SGD | small batch | balanced | standard for neural networks |
| SGD with momentum | small batch | smoother | deep networks, long valleys |
| Adam | small batch | robust default | most deep-learning applications |

## [46] text | p.14 | 2.3 Optimisation | 

Chapter Summary
• Data are stored as vectors and matrices; distances measure how alike examples are.
• Probability expresses uncertainty; Bayes’ theorem updates beliefs with evidence, and priors matter.
• Learning is optimisation: choose model settings that minimise an objective.
• Gradient descent and its stochastic variants are the workhorses of modern training; the learning rate is the key setting.
Exercises
2.1 In the medical-test example, roughly what fraction of positive results are true cases if the disease affects 10% of people?
2.2 Explain in words why a convex objective is easier to optimise than a non-convex one.
2.3 Describe what happens to gradient descent when the learning rate is far too large, and give an everyday example of positively correlated quantities.

## [47] text | p.15 | 3 Linear Models for Regression | 

Linear regression is the oldest and still one of the most useful learning methods. It is fast, easy to interpret and often a strong baseline. It also introduces, in their simplest form, ideas that recur throughout the book: a loss function, fitting by minimisation, overfitting and regularisation.

## [48] text | p.15 | 3.1 The Linear Model | 

Definition 3.1.1 (Linear regression) . Linear regression is a supervised method that predicts a continuous target as a weighted sum of the input features plus a constant. Each feature is multiplied by its own learned weight , the products are added together, and a fixed intercept is added to the total.
Weight. A weight (or coefficient ) is the learned number attached to a feature in a linear model. It states how much the prediction changes when that feature increases by one unit while all other features are held fixed. A positive weight raises the prediction; a negative weight lowers it; a weight near zero means the feature has little influence.
Intercept. The intercept (or bias term ) is the constant part of a linear model’s prediction: the value predicted when every feature equals zero. It allows the fitted line or plane to sit at any height rather than being forced through the origin.

## [49] formula | p.15 | 3.1 The Linear Model | 

Intercept. The intercept (or bias term ) is the constant part of a linear model’s prediction: the value predicted when every feature equals zero. It allows the fitted line or plane to sit at any height rather than being forced through the origin.
For a single feature the model is simply a straight line: predicted value = intercept + weight × feature. (3.1.1)
With several features the line becomes a flat plane or hyperplane , but the interpretation of each weight is the same.

## [50] text | p.15 | 3.2 Fitting by Least Squares | 

Residual. The residual of an example is the difference between its true target and the model’s prediction. Positive residuals mean the model predicted too low; negative residuals mean it predicted too high. Residuals are drawn as dotted vertical lines in Figure 3.2.1.
Mean squared error. The mean squared error (MSE) is the average of the squared residuals over a dataset. Squaring makes every error positive and penalises large errors much more heavily than small ones.
Definition 3.2.1 (Least squares) . The method of least squares chooses the weights and intercept that make the mean squared error on the training data as small as possible. For linear regression this best solution can be calculated directly with a standard formula, or found step by step with gradient descent.

## [51] figure | p.16 | 3.2 Fitting by Least Squares | Figure 3.2.1

Figure 3.2.1: A least-squares line fitted to 30 noisy observations. The dotted segments are residuals; the fitted line makes the sum of their squares as small as possible.
Description: Scatter plot of 30 noisy observations (blue dots). x axis 'Feature x' from 0 to 10, y axis 'Target y' from about 3 to 26. An orange straight least-squares line, legend 'Fit: y-hat = 1.91x + 3.43' (slope 1.91, intercept 3.43), rises from about y=3.4 at x=0 to about y=22.5 at x=10. Dotted vertical segments between each point and the line are the residuals.
Text inside figure: Observations | 25 | Fit: ̂ y = 1.91 x + 3.43 | 20 | Target y | 15 | 10 | 5 | 0 2 4 6 8 10 Feature x

## [52] text | p.16 | 3.2 Fitting by Least Squares | 

Worked Example: Reading a fitted model A model for house prices (in thousands of dollars) is fitted on area and age. It learns an intercept of 40, a weight of 2.1 on area in square metres, and a weight of − 1.5 on age in years. A 100 m 2 house aged 20 years is therefore predicted at 40 + 210 − 30 = 220 thousand dollars. Each extra square metre adds about $2 100 to the prediction; each additional year of age subtracts about $1 500. If the house actually sold for 235, the residual is + 15.
Noise. Noise is the part of a target’s variation that cannot be explained by the available features—caused by measurement error, unrecorded factors or genuine randomness. No model, however good, can predict noise; it sets a floor on achievable error.

## [53] text | p.16 | 3.3 Flexibility, Underfitting and Overfitting | 

Basis functions. Basis functions are fixed transformations of the original features—such as squares, cubes or smooth bumps—added as new columns so that a linear model can describe curved relationships. The model remains linear in its weights, so it is fitted in exactly the same way.
Polynomial regression. Polynomial regression is linear regression on powers of a feature (the feature, its square, its cube and so on). The highest power used, the degree , controls how many bends the fitted curve may have.
Underfitting. A model underfits when it is too simple to capture the real pattern in the data. It performs poorly on the training data and on new data alike.
Definition 3.3.1 (Overfitting) . A model overfits when it learns the noise and accidental quirks of its particular training sample along with the real pattern. It performs very well on the training data but noticeably worse on new data.

## [54] text | p.17 | 3.3 Flexibility, Underfitting and Overfitting | 

Figure 3.3.1 illustrates both failures on 15 noisy samples of a wave. A straight line cannot follow the curve; a moderate curve captures it well; a very flexible curve passes through every point and swings wildly between them.
y

## [55] figure | p.17 | 3.3 Flexibility, Underfitting and Overfitting | Figure 3.3.1

Figure 3.3.1: Polynomial regression of increasing degree. The dashed curve is the true underlying pattern.
Description: Three panels showing polynomial regression on 15 noisy samples of a wave (x from 0.0 to 1.0, y from about -1 to 1.3). A grey dashed curve is the true underlying pattern in each panel; the orange curve is the fit. 'Degree 1 (underfit)': a straight line sloping downward that cannot follow the wave. 'Degree 3 (good fit)': a smooth cubic curve that follows the wave closely. 'Degree 12 (overfit)': a wildly oscillating curve that passes through the points but swings sharply between them, with huge spikes near x=0 and x close to 1.
Text inside figure: Degree 1 (underfit) | Degree 3 (good fit) | Degree 12 (overfit) | 1 | 0 | −1 | 0.0 0.5 1.0 x | 0.0 0.5 1.0 x | 0.0 0.5 1.0 x

## [56] text | p.17 | 3.4 The Bias–Variance Trade-off | 

Bias. Bias is the systematic error a model makes because of the simplifying assumptions built into it. If the same kind of model were trained on many different samples, bias is how far its average prediction would still be from the truth. Simple models have high bias.
Variance. Variance is the error a model makes because it is sensitive to the particular training sample. It measures how much the model’s predictions would change if it were trained on a different sample from the same source. Flexible models have high variance.
Definition 3.4.1 (Bias–variance trade-off) . The bias–variance trade-off is the principle that a model’s expected error on new data consists of bias, variance and irreducible noise, and that making a model more flexible usually lowers bias while raising variance. The best model lies at the level of complexity where their combined error is smallest (Figure 3.4.1).

## [57] text | p.17 | 3.5 Regularisation | 

Definition 3.5.1 (Regularisation) . Regularisation is any technique that discourages a model from becoming unnecessarily complex, usually by adding a penalty for large weights to the training objective. It accepts a small increase in bias in exchange for a larger reduction in variance.
Ridge regression. Ridge regression adds a penalty proportional to the sum of the squared weights. It shrinks all weights smoothly towards zero, stabilises the model when features are strongly correlated, but rarely sets any weight exactly to zero.

## [58] figure | p.18 | 3.5 Regularisation | Figure 3.4.1

Figure 3.4.1: As complexity grows, bias falls and variance rises. Error on new data is lowest in between.
Description: Bias-variance trade-off plot. x axis 'Model complexity' (increasing to the right), y axis 'Error' from 0.0 to 1.4. Blue curve 'Bias^2' falls steadily from about 1.25 to about 0.05. Orange curve 'Variance' rises from about 0.03 to about 1.13. Red curve 'Expected test error' is U-shaped (high at both ends, minimum about 0.7 in the middle). A dotted horizontal line marks 'Irreducible noise' (about 0.08). A vertical dashed line labelled 'sweet spot' in the middle, where the bias and variance curves cross (error about 0.3) and the expected test error is lowest.
Text inside figure: 1.4 | Bias 2 | 1.2 | Variance Expected test error Irreducible noise | sweet spot | 1.0 | 0.8 | Error | 0.6 | 0.4 | 0.2 | Model complexity → 0.0

## [59] text | p.18 | 3.5 Regularisation | 

Lasso regression. Lasso regression adds a penalty proportional to the sum of the absolute values of the weights. It tends to drive many weights to exactly zero, so it performs automatic feature selection and produces simpler, more interpretable models.
Regularisation strength. The regularisation strength is the hyperparameter that controls how heavily the penalty counts relative to fitting the data. Zero means no regularisation; very large values force all weights towards zero. It is chosen using validation data.

## [60] table | p.18 | 3.5 Regularisation | Table 3.5.1

Table 3.5.1: Ordinary, ridge and lasso regression compared.
|  | Ordinary least squares | Ridge | Lasso |
|---|---|---|---|
| Penalty on weights | none | sum of squares | sum of absolute values |
| Direct formula available | yes | yes | no |
| Sets weights exactly to zero | no | no | yes |
| Handles correlated features | poorly | well | keeps one, drops others |
| Main benefit | simplicity | stability | feature selection |

## [61] text | p.18 | 3.5 Regularisation | 

Standardisation. Standardisation rescales each feature so that it has an average of zero and a standard deviation of one on the training data. It ensures that features measured in different units—metres and millimetres, dollars and cents—are treated on an equal footing by penalties and distance calculations.
Key Idea Always standardise features before applying ridge or lasso. Otherwise the penalty falls unequally on features merely because of the units in which they happen to be recorded.

## [62] text | p.18 | 3.6 Measuring Regression Quality | 

RMSE and MAE. The root mean squared error (RMSE) is the square root of the MSE; it is expressed in the units of the target and is sensitive to large errors. The mean absolute error (MAE) is the average size of the residuals ignoring their sign; it is easier to interpret and less affected by occasional extreme errors.

## [63] text | p.19 | 3.6 Measuring Regression Quality | 

Coefficient of determination. The coefficient of determination , written R 2 , is the fraction of the variation in the target that the model explains. A value of 1 is a perfect fit; 0 means the model does no better than always predicting the average; negative values mean it does worse.
Chapter Summary
• Linear regression predicts a weighted sum of features; each weight has a direct interpretation.
• Least squares chooses the weights that minimise the mean squared error.
• Too little flexibility underfits; too much overfits. The bias–variance trade-off explains why.
• Ridge and lasso penalties control overfitting; lasso also selects features.
Exercises
3.1 Using the house-price model above, predict the price of a 70 m 2 house aged 5 years.
3.2 A model has R 2 of 0.99 on training data and 0.41 on validation data. Diagnose the problem and suggest two remedies.
3.3 Explain why lasso can be used for feature selection but ridge cannot.
3.4 Why must features be standardised before regularisation?

## [64] text | p.20 | 4 Linear Models for Classification | 

In classification the target is a category rather than a number. One could run linear regression on labels coded as 0 and 1, but its outputs would not be valid probabilities and a few extreme examples could drag the boundary far from where it belongs. Logistic regression solves both problems and is the standard linear classifier.

## [65] formula | p.20 | 4.1 Logistic Regression | 

Classifier. A classifier is a model that assigns each input to one of a fixed set of categories, called classes . Many classifiers also report a score or probability expressing their confidence in each class.
Definition 4.1.1 (Logistic regression) . Logistic regression is a classification method that computes a weighted sum of the features, exactly as linear regression does, and then passes this score through the sigmoid function to obtain the probability that the example belongs to the positive class.
Sigmoid function. The sigmoid (or logistic ) function converts any real number into a value strictly between 0 and 1. Large positive scores map close to 1, large negative scores close to 0, and a score of zero maps to exactly one half: sigmoid ( z ) = 1 1 + e − z . (4.1.1)

## [66] text | p.20 | 4.1 Logistic Regression | 

Odds and log-odds. The odds of an event are its probability divided by the probability that it does not happen; odds of 3 mean “three times as likely to happen as not”. The log-odds is the natural logarithm of the odds. In logistic regression the weighted score is exactly the log-odds of the positive class, so each weight describes how a feature multiplies the odds.
Decision threshold. The decision threshold is the probability above which a classifier assigns the positive class. The default is one half, but it can be raised to reduce false alarms or lowered to catch more positives, depending on the costs of each kind of error.
Definition 4.1.2 (Decision boundary) . The decision boundary is the surface in feature space that separates the regions assigned to different classes. For logistic regression it is a straight line in two dimensions, a flat plane in three, and a hyperplane in general; such a classifier is called linear .

## [67] text | p.21 | 4.1 Logistic Regression | 

0.90
0.75
0.60
0.45
0.30
0.15
0.00
−5 0 5 z
−4 −2 0 2 4 x 1

## [68] figure | p.21 | 4.1 Logistic Regression | Figure 4.1.1

Figure 4.1.1: Left: the sigmoid function. Right: probability of class 1 predicted by logistic regression on two groups of points; the black line is the decision boundary at probability one half.
Description: Two panels. Left: the sigmoid function sigma(z) = 1/(1 + e^-z), z from about -8 to 8, output from 0.0 to 1.0; an S-shaped blue curve near 0 for large negative z, passing through 0.5 at z=0 (dotted guide lines at z=0 and at 0.5), and near 1 for large positive z. Right: 'Logistic regression: P(y = 1 | x)', axes x1 and x2 from -4 to 4. Two groups of points (blue class 0 in the lower left, red class 1 in the upper right) over a colour map of predicted probability of class 1 from blue (0.00) to red (about 0.90). A black straight diagonal line is the decision boundary where the probability is one half.
Text inside figure: Sigmoid σ ( z ) = 1/(1 + e − z ) | Logistic regression: P ( y = 1 ∣ x ) | 1.0 | 4 | 0.8 | 2 | 0.6 | 0 | x 2 | 0.4 | −2 | 0.2 | −4 | 0.0

## [69] text | p.21 | 4.2 Training a Classifier | 

Definition 4.2.1 (Cross-entropy loss) . Cross-entropy (or log loss ) is the standard loss for probabilistic classifiers. It is small when the model gives high probability to the correct class and grows without limit as the model becomes confidently wrong. Minimising cross-entropy is equivalent to maximising the likelihood of the observed labels.
Calibration. A classifier is well calibrated if its stated probabilities match observed frequencies: among all cases to which it assigns a 70% probability, about 70% actually belong to the positive class. Calibration matters whenever probabilities, not just decisions, are used downstream.
Linearly separable data. A dataset is linearly separable if a single straight line (or hyperplane) can divide the classes perfectly. On such data an unregularised logistic regression keeps increasing its weights indefinitely, becoming overconfident; a regularisation penalty prevents this.

## [70] text | p.21 | 4.2 Training a Classifier | 

Worked Example: Interpreting a credit model A logistic model for loan default gives the feature “number of late payments” a weight of 0.4. Raising a feature by one unit adds its weight to the log-odds, which multiplies the odds by about 1.5. So each additional late payment makes default roughly one and a half times as likely in odds terms, all else being equal. A weight of − 0.7 on “years with current employer” would instead halve the odds for each additional year.

## [71] text | p.21 | 4.3 More Than Two Classes | 

Softmax function. The softmax function turns a list of scores, one per class, into a list of probabilities that are all positive and add up to one. Higher scores receive larger probabilities, and the largest score receives the largest share.

## [72] text | p.22 | 4.3 More Than Two Classes | 

Definition 4.3.1 (Softmax (multinomial) regression) . Softmax regression extends logistic regression to many classes. It learns a separate weight vector for each class, computes one score per class, and converts the scores into probabilities with the softmax function. It is the standard output layer of neural-network classifiers.
One-versus-rest. One-versus-rest is a strategy for multiclass problems that trains one binary classifier per class, each separating that class from all the others, and predicts the class whose classifier is most confident. It allows any binary method to handle many classes.
Worked Example: From scores to probabilities A three-class model outputs scores of 2.0 for “cat”, 1.0 for “dog” and 0.1 for “rabbit”. Softmax converts these to probabilities of about 66%, 24% and 10%. The model predicts “cat”, but it is noticeably less certain than the gap between the raw scores might suggest.

## [73] text | p.22 | 4.4 Generative and Discriminative Approaches | 

Discriminative model. A discriminative model learns the boundary between classes directly— it estimates the probability of each class given the features, without describing how the features themselves are distributed. Logistic regression, support vector machines and most neural networks are discriminative.
Generative model. A generative model learns how the data of each class are produced— the typical feature values for each class and how common each class is—and then uses Bayes’ theorem to decide which class most probably produced a new example. Naïve Bayes (Chapter 6) is generative.

## [74] table | p.22 | 4.4 Generative and Discriminative Approaches | Table 4.4.1

Table 4.4.1: Generative versus discriminative classification.
|  | Generative | Discriminative |
|---|---|---|
| What it learns | how each class produces data | where the class boundary lies |
| Examples | Naïve Bayes, discriminant analysis | logistic regression, SVM, neural nets |
| With little data | often better | may overfit |
| With lots of data | limited by its assumptions | usually more accurate |
| Can create new examples | yes | no |
| Missing feature values | handled naturally | need filling in first |

## [75] text | p.22 | 4.4 Generative and Discriminative Approaches | 

Key Idea Linear and logistic regression follow the same recipe: a weighted sum of features, a function that converts the sum into a prediction of the right kind, and a loss derived from likelihood. This recipe, known as the generalised linear model , extends to counts, durations and other target types.

## [76] text | p.23 | 4.4 Generative and Discriminative Approaches | 

Chapter Summary
• Logistic regression converts a linear score into a probability with the sigmoid; its boundary is a hyperplane.
• It is trained by minimising cross-entropy; weights describe multiplicative changes in odds.
• Softmax regression and one-versus-rest extend binary classifiers to many classes.
• Discriminative models learn boundaries; generative models learn how each class produces data.
Exercises
4.1 Why is linear regression a poor choice for predicting a yes/no outcome?
4.2 A spam filter’s threshold is raised from 0.5 to 0.9. What happens to false alarms and to missed spam?
4.3 A weight of 0.7 in a logistic model multiplies the odds by about 2. Explain what this means in plain language.
4.4 Name one situation where a generative classifier might be preferred over a discrimina- tive one.

## [77] text | p.24 | 5 Model Evaluation and Selection | 

A model is only as trustworthy as the procedure used to evaluate it. Many models have failed in practice not because the algorithm was poor but because their performance was measured on data that had, directly or indirectly, influenced training. This chapter explains how to split data, which measures to report, and how to choose between models without fooling ourselves.

## [78] text | p.24 | 5.1 Splitting the Data | 

Training set. The training set is the portion of the data used to fit the model’s parameters. The model is allowed to see and adapt to every example in it.
Validation set. The validation set is a separate portion of the data, not used for fitting, that is used to compare candidate models and choose hyperparameters. Because decisions are made by looking at it, it gradually becomes less reliable as an estimate of true performance.
Definition 5.1.1 (Test set) . The test set is a final portion of the data, kept completely untouched until all modelling decisions have been made, and used exactly once to estimate how the chosen model will perform on genuinely new data.

## [79] text | p.24 | 5.1 Splitting the Data | 

Definition 5.1.1 (Test set) . The test set is a final portion of the data, kept completely untouched until all modelling decisions have been made, and used exactly once to estimate how the chosen model will perform on genuinely new data.
Definition 5.1.2 (Data leakage) . Data leakage occurs when information that would not be available at prediction time, or information from the evaluation data, finds its way into training. Leakage makes a model appear far better than it really is. A classic example is calculating feature averages for scaling on the full dataset before splitting it.
Avoid data leakage Every step that learns anything from data—scaling, filling missing values, selecting features—must be fitted on the training portion only and then applied unchanged to validation and test data. For time-ordered data, always train on the past and evaluate on the future.

## [80] text | p.24 | 5.2 Cross-Validation | 

Definition 5.2.1 ( k-fold cross-validation) . k-fold cross-validation divides the training data into k equal parts, called folds . The model is trained k times, each time holding out a different fold for evaluation and training on the rest. The k scores are averaged to give a more reliable estimate than a single split (Figure 5.2.1).

## [81] text | p.25 | 5.2 Cross-Validation | 

Cross-validation score = average of the five scores

## [82] figure | p.25 | 5.2 Cross-Validation | Figure 5.2.1

Figure 5.2.1: Five-fold cross-validation. Every example is used for validation exactly once.
Description: Diagram of five-fold cross-validation. Five rows labelled 'Round 1' to 'Round 5', each made of five equal blocks (folds); in every round a different single fold is the validation fold and the other four are training folds (legend: training fold, validation fold). Each round produces a score (score 1 ... score 5). Bottom line: 'Cross-validation score = average of the five scores'. Every example is used for validation exactly once.
Text inside figure: training fold validation fold | Round 1 score 1 | Round 2 score 2 | Round 3 score 3 | Round 4 score 4 | Round 5 score 5

## [83] text | p.25 | 5.2 Cross-Validation | 

Stratified cross-validation. Stratified cross-validation builds the folds so that each one con- tains the same proportion of every class as the full dataset. It is essential when some classes are rare.
Leave-one-out cross-validation. Leave-one-out cross-validation is the extreme case in which each fold contains a single example. It uses the data as fully as possible but requires training as many models as there are examples.
Nested cross-validation. Nested cross-validation places one cross-validation loop, used to tune hyperparameters, inside another, used to estimate final performance. It prevents the optimistic bias that arises when the same folds are used both to choose a model and to report its score.

## [84] text | p.25 | 5.3 Measuring Classification Performance | 

Definition 5.3.1 (Confusion matrix) . A confusion matrix is a table that counts, for every combination of true class and predicted class, how many examples fall into that combina- tion. Its diagonal holds correct predictions; every off-diagonal cell is a specific kind of mistake.
True/false positives and negatives. In a binary problem, a true positive is a positive case correctly flagged; a false positive (or false alarm ) is a negative case wrongly flagged; a false negative (or miss ) is a positive case not flagged; and a true negative is a negative case correctly left alone.

## [85] table | p.25 | 5.3 Measuring Classification Performance | Table 5.3.1

Table 5.3.1: The binary confusion matrix.
|  |  | Predicted Positive | Predicted Negative |
|---|---|---|---|
| Actual | Positive | True positive (TP) | False negative (FN) |
|  | Negative | False positive (FP) | True negative (TN) |

## [86] text | p.25 | 5.3 Measuring Classification Performance | 

Accuracy. Accuracy is the fraction of all predictions that are correct. It is easy to understand but misleading when one class is much more common than the other.

## [87] text | p.26 | 5.3 Measuring Classification Performance | 

Definition 5.3.2 (Precision) . Precision is the fraction of cases flagged as positive that really are positive. It answers: “When the model raises an alarm, how often is it right?”
Definition 5.3.3 (Recall) . Recall (or sensitivity ) is the fraction of truly positive cases that the model manages to flag. It answers: “Of all the cases we needed to find, how many did we find?”
Specificity. Specificity is the fraction of truly negative cases that the model correctly leaves unflagged.
F1 score. The F1 score combines precision and recall into one number using their harmonic mean. It is high only when both are high, making it a good single summary for imbalanced problems.

## [88] table | p.26 | 5.3 Measuring Classification Performance | Table 5.3.2

Table 5.3.2: Classification measures derived from the confusion matrix.
| Measure | Calculation | Question answered |
|---|---|---|
| Accuracy | (TP + TN) / all | What fraction is correct? |
| Precision | TP / (TP + FP) | How reliable are the alarms? |
| Recall | TP / (TP + FN) | How many positives were found? |
| Specificity | TN / (TN + FP) | How many negatives were cleared? |
| F1 score | harmonic mean of precision and recall | Balance of the two |

## [89] text | p.26 | 5.3 Measuring Classification Performance | 

Worked Example: Why accuracy can mislead A fraud detector is tested on 10 000 transactions, 100 of which are fraudulent. It flags 120 transactions, 80 of them truly fraudulent. Accuracy is 99.4%, precision is 67% (80 of 120 alarms are real), recall is 80% (80 of 100 frauds caught), and F1 is about 73%. A useless model that never flags anything would still score 99.0% accuracy—but 0% recall. On imbalanced data, always report precision and recall.
Definition 5.3.4 (ROC curve) . The receiver operating characteristic (ROC) curve shows how a classifier’s rate of true positives and rate of false alarms change together as its decision threshold is moved from strict to lenient (Figure 5.3.1). A curve that bows towards the top-left corner indicates a strong classifier.

## [90] text | p.26 | 5.3 Measuring Classification Performance | 

AUC. The area under the ROC curve (AUC) summarises the curve in one number between 0.5 and 1. It equals the probability that the model gives a randomly chosen positive case a higher score than a randomly chosen negative case: 0.5 is random guessing, 1.0 is perfect ranking.

## [91] text | p.26 | 5.4 Choosing Hyperparameters | 

Grid search. Grid search tries every combination of hyperparameter values from a predefined list and keeps the one with the best validation score. It is simple but becomes very expensive as the number of hyperparameters grows.
Random search. Random search tries randomly chosen combinations of hyperparameter values. For the same budget it usually finds better settings than a grid, because in most

## [92] figure | p.27 | 5.4 Choosing Hyperparameters | Figure 5.3.1

Figure 5.3.1: ROC curves for two classifiers on the same test data.
Description: ROC curves for two classifiers on the same test data. x axis 'False positive rate' 0.0 to 1.0, y axis 'True positive rate' 0.0 to 1.0. Blue curve 'Logistic regression (AUC=0.86)'. Orange curve 'k-NN (k=15) (AUC=0.95)', lying above the blue curve and closer to the top-left corner (better classifier, higher AUC). Grey dashed diagonal 'Random guess' (AUC 0.5).
Text inside figure: 1.0 | 0.8 | True positive rate | 0.6 | 0.4 | 0.2 | Logistic regression (AUC=0.86) | k-NN (k=15) (AUC=0.95) Random guess | 0.0 | 0.0 0.2 0.4 0.6 0.8 1.0 False positive rate

## [93] text | p.27 | 5.4 Choosing Hyperparameters | 

problems only a few hyperparameters really matter.
Bayesian optimisation. Bayesian optimisation builds a statistical model of how the validation score depends on the hyperparameters and uses it to choose the next combination most likely to improve on the best so far. It is efficient when each training run is costly.

## [94] text | p.27 | 5.5 Diagnosing Problems | 

Learning curve. A learning curve plots training and validation error against training time or the amount of training data. The size and trend of the gap between the two curves reveal whether a model is underfitting or overfitting.
Early stopping. Early stopping halts iterative training at the point where validation error stops improving and keeps the best model seen so far. It is a simple and highly effective way to prevent overfitting (Figure 5.5.1).

## [95] figure | p.27 | 5.5 Diagnosing Problems | Figure 5.5.1

Figure 5.5.1: Training and validation loss during training. The widening gap after the dashed line signals overfitting.
Description: Training and validation loss versus training epoch. x axis 'Epoch' 0 to 100, y axis 'Loss' 0.0 to 1.2. Blue 'Training loss' falls from about 1.2 to about 0.05 and keeps decreasing. Orange 'Validation loss' falls from about 1.25 to a minimum of about 0.17 near epoch 76, then flattens and rises slightly to about 0.18 by epoch 100. A vertical dashed line at about epoch 76 is labelled 'early stop'. The widening gap between the curves after the dashed line signals overfitting.
Text inside figure: Training loss | 1.2 | Validation loss | 1.0 | early stop | 0.8 | Loss | 0.6 | 0.4 | 0.2 | 0.0 | 0 20 40 60 80 100 Epoch

## [96] table | p.28 | 5.5 Diagnosing Problems | Table 5.5.1

Table 5.5.1: Reading training and validation errors.
| Training error | Validation error | Diagnosis | Remedies |
|---|---|---|---|
| High | High | Underfitting (high bias) | richer features, more flexible model, less regularisation, longer training |
| Low | High | Overfitting (high variance) | more data, regularisation, simpler model, early stopping, augmentation |
| Low | Low and close | Good fit | confirm once on the test set |

## [97] text | p.28 | 5.5 Diagnosing Problems | 

Chapter Summary
• Keep training, validation and test data separate; use the test set once.
• Fit every preprocessing step on training data only to avoid leakage.
• Use cross-validation when data are limited.
• Choose measures that match the problem; on imbalanced data, rely on precision, recall, F1 and AUC.
Exercises
5.1 The fraud model’s threshold is lowered and it now flags 300 transactions, 95 of them fraudulent. Calculate its precision and recall.
5.2 Explain why scaling features before splitting the data leaks information.
5.3 You have six hyperparameters and budget for 60 training runs. Why might random search beat a grid?
5.4 What AUC would a model that outputs random scores achieve, and why?

## [98] text | p.29 | 6 Nearest Neighbours and Naïve Bayes | 

This chapter presents two classic classifiers built on opposite philosophies. k-nearest neigh- bours makes almost no assumptions about the data and simply remembers the training examples. Naïve Bayes makes one strong simplifying assumption and in return learns from a single pass over the data. Both remain valuable baselines.

## [99] text | p.29 | 6.1 k-Nearest Neighbours | 

Definition 6.1.1 ( k-nearest neighbours) . k-nearest neighbours ( k-NN) is a method that predicts the target of a new example by finding the k training examples most similar to it. For classification it returns the most common class among those neighbours; for regression it returns the average of their targets.
Instance-based (lazy) learning. An instance-based or lazy learner does no work during training beyond storing the examples. All computation is postponed until a prediction is requested, when the stored examples are consulted directly. k-NN is the standard example.
Majority vote. A majority vote assigns the class that occurs most often among a group of examples or models. In a weighted vote, closer or more reliable voters count for more, which also helps to break ties.

## [100] text | p.29 | 6.1 k-Nearest Neighbours | 

Majority vote. A majority vote assigns the class that occurs most often among a group of examples or models. In a weighted vote, closer or more reliable voters count for more, which also helps to break ties.
Number of neighbours. The number of neighbours , k , is the key hyperparameter of k-NN. A small k follows every local detail of the data, including noise; a large k averages over a wide area and produces smoother but less detailed boundaries (Figure 6.1.1).

## [101] figure | p.29 | 6.1 k-Nearest Neighbours | Figure 6.1.1

Figure 6.1.1: Decision regions of k-NN on two interleaved crescents. One neighbour overfits; seventy- five oversmooth.
Description: Three panels showing decision regions of k-NN on two interleaved crescents of blue and red points. 'k = 1': jagged, highly fragmented boundary with small islands around individual points (overfits). 'k = 15': a moderately smooth boundary that follows the shape of the crescents well. 'k = 75': a very smooth, almost straight diagonal boundary that ignores detail and misclassifies some points (oversmooths).
Text inside figure: k = 1 k = 15 k = 75

## [102] text | p.30 | 6.1 k-Nearest Neighbours | 

Euclidean, Manhattan and cosine distance. The Euclidean distance is the straight-line distance between two points. The Manhattan distance adds up the differences along each feature separately, like walking along city blocks. The cosine distance compares only the directions of two vectors, ignoring their lengths, and is widely used for text and embeddings.

## [103] table | p.30 | 6.1 k-Nearest Neighbours | Table 6.1.1

Table 6.1.1: Common distance measures and where they are used.
| Distance | Idea | Typical use |
|---|---|---|
| Euclidean | straight-line distance | continuous measurements |
| Manhattan | sum of differences along each axis | grid-like data, robustness to outliers |
| Cosine | difference in direction only | documents, word and image embeddings |
| Hamming | number of positions that differ | binary codes, categorical data |

## [104] text | p.30 | 6.1 k-Nearest Neighbours | 

Feature scaling. Feature scaling puts all features on comparable numeric ranges before dis- tances are computed. Without it, a feature measured in thousands (such as income) would overwhelm one measured in single digits (such as number of children), regardless of which is more informative.
Worked Example: Classifying a new customer A bank stores past customers described by scaled income and scaled credit history, each labelled “repaid” or “defaulted”. For a new applicant, it finds the five most similar past customers: four repaid and one defaulted. With k = 5 the applicant is classified as likely to repay, and the vote fraction—four in five—gives a rough confidence of 80%.

## [105] text | p.30 | 6.1 k-Nearest Neighbours | 

Definition 6.1.2 (Curse of dimensionality) . The curse of dimensionality is the collection of problems that arise as the number of features grows: the space becomes so vast that any realistic dataset covers it only sparsely, and the distances between points become nearly equal, so that the idea of a “nearest” neighbour loses its meaning.
Approximate nearest-neighbour search. Approximate nearest-neighbour search uses specialised index structures to find points that are very close to—but not guaranteed to be exactly—the nearest neighbours, trading a tiny loss of accuracy for very large gains in speed. It underpins modern similarity search and vector databases.

## [106] text | p.30 | 6.2 Naïve Bayes | 

Definition 6.2.1 (Naïve Bayes classifier) . A Naïve Bayes classifier is a generative classifier that applies Bayes’ theorem to estimate how probable each class is for a new example, under the simplifying assumption that all features are independent of one another once the class is known.
Naïve independence assumption. The naïve independence assumption states that, within each class, knowing the value of one feature tells us nothing about the value of any other. It is

## [107] text | p.31 | 6.2 Naïve Bayes | 

almost never exactly true, but it allows the model to be learned from simple per-feature counts and averages.
Prior and posterior probability. The prior probability of a class is how common it is before any features are examined—for example, the proportion of all e-mails that are spam. The posterior probability is the updated probability of the class after the features of a specific example have been taken into account.
Gaussian, Bernoulli and multinomial Naïve Bayes. These variants differ in how they model each feature within a class. Gaussian Naïve Bayes assumes continuous features follow a bell curve; Bernoulli Naïve Bayes models whether each feature is present or absent; multinomial Naïve Bayes models how many times each feature occurs, as with word counts in a document.

## [108] text | p.31 | 6.2 Naïve Bayes | 

Definition 6.2.2 (Laplace smoothing) . Laplace (add-one) smoothing adds a small imaginary count to every feature value in every class before probabilities are calculated. It prevents a value never seen with a class in training from receiving a probability of exactly zero, which would otherwise veto that class outright.
Worked Example: Filtering a message In a training set, 40% of messages are spam. The word “offer” appears in most spam but few genuine messages; the word “meeting” appears in many genuine messages and almost no spam. A new message contains “offer” but not “meeting”. Both clues point the same way, so multiplying the prior by the per-word evidence for each class leaves spam roughly four times more probable than genuine mail. The message is classified as spam with a posterior probability of about 80%.

## [109] text | p.31 | 6.2 Naïve Bayes | 

Probability calibration. Probability calibration is the agreement between a model’s stated probabilities and actual outcome frequencies. Naïve Bayes usually ranks examples well but is poorly calibrated: because it treats correlated clues as independent evidence, it tends to be overconfident.

## [110] table | p.31 | 6.2 Naïve Bayes | Table 6.2.1

Table 6.2.1: k-nearest neighbours versus Naïve Bayes.
|  | k-NN | Naïve Bayes |
|---|---|---|
| Training effort | none (stores data) | one pass of counting |
| Prediction effort | high (compares with all data) | very low |
| Main assumption | similar inputs, similar outputs | features independent within class |
| Needs feature scaling | yes | no |
| Many features | struggles | handles well |
| Typical strength | flexible boundaries | text classification |

## [111] text | p.31 | 6.2 Naïve Bayes | 

Chapter Summary
• k-NN predicts from the labels of the most similar training examples; k controls smoothness.
• Distance-based methods require scaling and suffer from the curse of dimensionality.
• Naïve Bayes combines class priors with per-feature evidence under an independence

## [112] text | p.32 | 6.2 Naïve Bayes | 

assumption.
• Laplace smoothing prevents unseen values from vetoing a class.
Exercises
6.1 Why does k-NN with a single neighbour always classify the training data perfectly?
6.2 Give an example of two features that clearly violate the naïve independence assumption.
6.3 Explain why scaling is essential for k-NN but unnecessary for Naïve Bayes.
6.4 Without Laplace smoothing, what happens when a test e-mail contains a word never seen in spam?

## [113] text | p.33 | 7 Trees, Ensembles and Support Vector Machines | 

This chapter covers three of the most effective families of supervised learners for structured, tabular data. Decision trees are easy to read and handle mixed feature types. Ensembles of trees—random forests and gradient boosting—are often the most accurate off-the-shelf models available. Support vector machines bring a geometric view of classification and the powerful idea of kernels.

## [114] text | p.33 | 7.1 Decision Trees | 

Definition 7.1.1 (Decision tree) . A decision tree is a model that makes predictions by asking a sequence of simple yes/no questions about the features, each answer leading to the next question, until a final answer is reached. It is drawn as an upside-down tree (Figure 7.1.1).
Root, internal node and leaf. The root is the first question asked. Each internal node is a later question, usually of the form “is this feature above a threshold?”. Each leaf is an end point that holds a prediction—a class for classification, an average value for regression.

## [115] figure | p.33 | 7.1 Decision Trees | Figure 7.1.1

Figure 7.1.1: A two-level decision tree for loan approval. Every path from the root to a leaf is a readable rule.
Description: Two-level decision tree for loan approval. Root node: 'Income above 40k?'. Branch 'no' (left) leads to the node 'Has guarantor?': if 'yes' -> leaf 'Approve'; if 'no' -> leaf 'Reject'. Branch 'yes' (right) leads to the node 'Debt ratio above 0.45?': if 'yes' -> leaf 'Reject'; if 'no' -> leaf 'Approve'. So: income above 40k AND debt ratio above 0.45 -> Reject; income above 40k AND debt ratio 0.45 or below -> Approve; income 40k or below with a guarantor -> Approve; income 40k or below without a guarantor -> Reject. Leaves are orange boxes, decision nodes are blue rounded boxes.
Text inside figure: Income above 40k? | no | yes | Has guarantor? | Debt ratio above 0.45? | yes | yes | no | no | Approve | Reject | Reject | Approve

## [116] text | p.33 | 7.1 Decision Trees | 

Split. A split is the question asked at a node, which divides the examples reaching that node into groups. Tree-building algorithms choose, at each node, the feature and threshold whose split best separates the classes.
Impurity. Impurity measures how mixed the classes are within a group of examples. It is zero when all examples share one class and largest when the classes are evenly mixed (Figure 7.1.2). The two most common measures are entropy and the Gini index .
Entropy. Entropy , borrowed from information theory, measures the average uncertainty about the class of an example drawn at random from a group. It is measured in bits: a group

## [117] text | p.34 | 7.1 Decision Trees | 

split evenly between two classes has an entropy of one bit; a pure group has zero.
Gini index. The Gini index is the probability that two examples drawn at random from a group belong to different classes. It behaves very similarly to entropy and is slightly faster to compute.
Definition 7.1.2 (Information gain) . Information gain is the reduction in impurity achieved by a split: the impurity of the parent group minus the size-weighted average impurity of the child groups. The tree-building algorithm greedily chooses the split with the largest gain at every node.

## [118] figure | p.34 | 7.1 Decision Trees | Figure 7.1.2

Figure 7.1.2: Three impurity measures for a two-class group, as the proportion of one class varies.
Description: Three impurity measures for a two-class group as the proportion of class 1, p, varies from 0.0 to 1.0 (x axis); y axis 'Impurity' 0.0 to 1.0. Blue 'Entropy (bits)': dome shape, 0 at p=0 and p=1, maximum 1.0 at p=0.5. Orange 'Gini x2': almost the same dome, slightly below entropy, also maximum 1.0 at p=0.5. Green 'Misclassification': a tent (triangle) shape with straight lines, 0 at p=0 and p=1, maximum 0.5 at p=0.5.
Text inside figure: 1.0 | 0.8 | 0.6 | Impurity | 0.4 | 0.2 | Entropy (bits) Gini ×2 | Misclassification | 0.0 | 0.0 0.2 0.4 0.6 0.8 1.0 Proportion of class 1, p

## [119] text | p.34 | 7.1 Decision Trees | 

Pruning. Pruning limits the size of a tree to prevent overfitting. Pre-pruning stops growth early, for example by capping depth or requiring a minimum number of examples per leaf. Post-pruning grows a full tree and then removes branches that do not improve validation performance.

## [120] text | p.34 | 7.2 Ensemble Methods | 

Ensemble. An ensemble is a model formed by combining the predictions of several individual models, called base learners , usually by averaging or voting. A well-built ensemble is more accurate and more stable than any of its members, provided the members are reasonably accurate and make different mistakes.
Bootstrap sample. A bootstrap sample is a new dataset of the same size as the original, created by drawing examples at random with replacement . Some examples appear several times and about a third do not appear at all; these are called out-of-bag examples.
Bagging. Bagging (bootstrap aggregating) trains each base learner on its own bootstrap sample and averages their predictions. Because each learner sees slightly different data, their errors partly cancel, reducing variance.

## [121] text | p.34 | 7.2 Ensemble Methods | 

Bagging. Bagging (bootstrap aggregating) trains each base learner on its own bootstrap sample and averages their predictions. Because each learner sees slightly different data, their errors partly cancel, reducing variance.
Definition 7.2.1 (Random forest) . A random forest is a bagged ensemble of decision trees in which, at every split, each tree may consider only a random subset of the features. This extra randomness makes the trees more different from one another and the ensemble

## [122] text | p.35 | 7.2 Ensemble Methods | 

more accurate. Random forests are robust, need little tuning and are a strong default for tabular data.
Feature importance. Feature importance is a score indicating how much each feature con- tributes to a model’s predictions, for example by how much it reduces impurity across all the splits in which it is used, or by how much accuracy drops when its values are randomly shuffled.
Boosting. Boosting builds an ensemble sequentially. Each new base learner concentrates on the examples that the ensemble built so far still gets wrong, so the combined model improves step by step. Boosting mainly reduces bias.

## [123] text | p.35 | 7.2 Ensemble Methods | 

Boosting. Boosting builds an ensemble sequentially. Each new base learner concentrates on the examples that the ensemble built so far still gets wrong, so the combined model improves step by step. Boosting mainly reduces bias.
Definition 7.2.2 (Gradient boosting) . Gradient boosting is the most widely used form of boosting. Each new small tree is trained to predict the remaining errors of the current ensemble, and its contribution is scaled down by a shrinkage factor (learning rate) before being added. Popular implementations such as XGBoost, LightGBM and CatBoost frequently deliver the best accuracy on tabular data.

## [124] table | p.35 | 7.2 Ensemble Methods | Table 7.2.1

Table 7.2.1: Bagging versus boosting.
|  | Bagging / random forest | Gradient boosting |
|---|---|---|
| How learners are trained | independently, in parallel | one after another |
| Typical base learner | deep trees | shallow trees |
| Mainly reduces | variance | bias |
| Risk of overfitting | low | higher; needs early stopping |
| Key settings | number of trees, features per split | number of trees, depth, learning rate |

## [125] text | p.35 | 7.3 Support Vector Machines | 

Hyperplane. A hyperplane is the generalisation of a straight line to any number of dimensions: a line in two dimensions, a flat plane in three, and a flat surface of one fewer dimension in general. It divides the space into two halves.
Margin. The margin of a linear classifier is the width of the empty corridor between its decision boundary and the nearest training examples of either class. A wider margin leaves more room for error on new data and tends to generalise better.
Definition 7.3.1 (Support vector machine) . A support vector machine (SVM) is a classifier that, among all boundaries that separate the classes, chooses the one with the widest possible margin. Its decision depends only on the few training examples closest to the boundary.
Support vectors. Support vectors are the training examples that lie on the edge of the margin or inside it. They alone determine the position of the boundary; all other examples could be removed without changing the model (Figure 7.3.1, left).

## [126] text | p.35 | 7.3 Support Vector Machines | 

Support vectors. Support vectors are the training examples that lie on the edge of the margin or inside it. They alone determine the position of the boundary; all other examples could be removed without changing the model (Figure 7.3.1, left).
Soft margin. A soft-margin SVM allows some training examples to fall inside the margin or on the wrong side, paying a penalty for each violation. The hyperparameter C sets the price

## [127] text | p.36 | 7.3 Support Vector Machines | 

x 2
−4 −2 0 2 4 x 1
−1 0 1 2 x 1

## [128] figure | p.36 | 7.3 Support Vector Machines | Figure 7.3.1

Figure 7.3.1: Left: a linear SVM with its margin (dashed) and support vectors (circled). Right: a kernel SVM drawing a curved boundary between two interleaved crescents.
Description: Two panels. Left, 'Maximum-margin hyperplane': axes x1 and x2 from -4 to 4. Blue points in the lower left, red points in the upper right. A solid black diagonal line is the decision boundary; two dashed parallel lines on either side mark the margin. Three support vectors are circled: one blue point on the lower-left dashed margin line and two red points on the upper-right dashed margin line. Right, 'RBF kernel boundary': x1 from -1 to 2, x2 from -1 to 1.5; two interleaved crescents (blue upper, red lower) separated by a curved black boundary, with blue and pink shaded background regions - a kernel SVM drawing a curved (non-linear) boundary.
Text inside figure: Maximum-margin hyperplane | 1.5 RBF kernel boundary | 4 | 3 | 1.0 | 2 | 1 | 0.5 | 0 | 0.0 | −1 | −2 | −0.5 | −3 | −4 | −1.0

## [129] text | p.36 | 7.3 Support Vector Machines | 

of violations: a large C fits the training data tightly; a small C prefers a wide, tolerant margin.
Hinge loss. Hinge loss is the loss used by SVMs. It is zero for examples classified correctly with room to spare, and grows steadily for examples that are inside the margin or misclassified.
Definition 7.3.2 (Kernel and the kernel trick) . A kernel is a similarity function that behaves like a dot product in some richer, transformed feature space. The kernel trick lets an algo- rithm that relies only on dot products, such as the SVM, work in that richer space without ever computing the transformation explicitly, allowing curved decision boundaries at modest cost.

## [130] table | p.36 | 7.3 Support Vector Machines | Table 7.3.1

Table 7.3.1: Common kernels.
| Kernel | Effect | Settings to tune |
|---|---|---|
| Linear | straight boundaries in the original space | C only |
| Polynomial | boundaries built from feature interactions | degree, C |
| Radial basis function | smooth, flexible, local boundaries | width (gamma), C |

## [131] text | p.36 | 7.3 Support Vector Machines | 

Key Idea Kernels let linear algorithms learn nonlinear patterns. Any method that can be written in terms of similarities between pairs of examples—including ridge regression and principal component analysis—can be “kernelised” in the same way.

## [132] text | p.37 | 7.3 Support Vector Machines | 

Chapter Summary
• Decision trees split greedily to reduce impurity; pruning controls overfitting.
• Random forests average many decorrelated trees; boosting adds trees that correct earlier errors.
• SVMs choose the widest-margin boundary; C trades margin width against training errors.
• Kernels give linear methods nonlinear power.
Exercises
7.1 Why are single decision trees unstable, and how do random forests fix this?
7.2 Explain why boosting uses shallow trees while random forests use deep ones.
7.3 What happens to the SVM boundary if a training example far from the margin is deleted?
7.4 Describe the effect of making the RBF kernel width very small.

## [133] text | p.38 | 8 Neural Networks | 

Neural networks build complex functions by connecting many simple units. A single artificial neuron is little more than a linear model followed by a nonlinear function; the power of a network comes from stacking such units in layers. With enough data and computing power, deep networks have become the leading approach for images, speech and language.

## [134] text | p.38 | 8.1 From Neurons to Networks | 

Definition 8.1.1 (Artificial neuron) . An artificial neuron (or unit ) computes a weighted sum of its inputs, adds a bias, and passes the result through an activation function to produce a single output. It is loosely inspired by biological neurons, which combine incoming signals and fire when stimulated enough.
Perceptron. The perceptron is the earliest neural model: a single neuron whose output is 1 if its weighted sum exceeds a threshold and 0 otherwise. Its learning rule adjusts the weights only when it makes a mistake, and is guaranteed to succeed whenever the classes can be separated by a straight line.
XOR problem. The XOR problem asks a model to output “yes” when exactly one of two binary inputs is on. No single straight line can separate these cases, so a single perceptron cannot solve it. The problem showed that hidden layers are needed for nonlinear patterns.

## [135] text | p.38 | 8.1 From Neurons to Networks | 

Layer. A layer is a group of neurons that all receive the same inputs and operate in parallel. The input layer holds the features, the output layer produces the prediction, and any layers in between are hidden layers , so called because their values are never directly observed.
Definition 8.1.2 (Multi-layer perceptron) . A multi-layer perceptron (MLP), or feed-forward network , is a network of fully connected layers in which information flows in one direction, from input through hidden layers to output (Figure 8.1.1). It can be viewed as a linear model whose input features are themselves learned.
Deep learning. Deep learning is machine learning with neural networks that have many hidden layers. Each successive layer builds more abstract features from the previous one—for images, edges become textures, textures become parts, and parts become objects.

## [136] text | p.39 | 8.1 From Neurons to Networks | 

Input Hidden 1 Hidden 2 Output

## [137] figure | p.39 | 8.1 From Neurons to Networks | Figure 8.1.1

Figure 8.1.1: A fully connected network with three inputs, two hidden layers of four units, and two outputs. Every arrow carries its own learned weight—46 parameters in all, including biases.
Description: Diagram of a fully connected feed-forward neural network, drawn left to right with column labels 'Input', 'Hidden 1', 'Hidden 2', 'Output'. Input layer: 3 circles. Hidden layer 1: 4 circles. Hidden layer 2: 4 circles. Output layer: 2 circles (orange). Every unit is connected by an arrow to every unit of the next layer, and each arrow carries its own learned weight. Total parameters: 46, including biases (weights 3x4 + 4x4 + 4x2 = 36, biases 4 + 4 + 2 = 10).

## [138] text | p.39 | 8.2 Activation Functions | 

Definition 8.2.1 (Activation function) . An activation function is the nonlinear function applied to each neuron’s weighted sum. Without it, any number of stacked layers would collapse into a single linear model; with it, networks can represent highly nonlinear patterns.
ReLU. The rectified linear unit (ReLU) outputs its input unchanged when it is positive and zero otherwise. It is cheap to compute and does not weaken learning signals for positive inputs, making it the default choice for hidden layers.
Sigmoid and tanh. The sigmoid squashes its input into the range 0 to 1, and tanh into the range − 1 to 1. Both flatten out for large inputs, which can slow learning in deep networks, but the sigmoid remains the natural output for yes/no predictions.

## [139] figure | p.39 | 8.2 Activation Functions | Figure 8.2.1

Figure 8.2.1: Common activation functions.
Description: Plot of common activation functions, z on the x axis from -4 to 4, output on the y axis from -1 to 3, with axes lines through zero. Blue 'Sigmoid': S-curve rising from 0 to 1, equal to 0.5 at z=0. Orange 'tanh': S-curve from -1 to 1, equal to 0 at z=0. Green 'ReLU': 0 for negative z and the straight line y = z for positive z (reaches 3 at z=3). Purple dashed 'Leaky ReLU': like ReLU for positive z, but with a small positive slope for negative z (about -0.4 at z=-4).
Text inside figure: 3 Sigmoid tanh ReLU | 2 | Leaky ReLU | 1 | 0 | −1 | −4 −3 −2 −1 0 1 2 3 4 z

## [140] table | p.40 | 8.2 Activation Functions | Table 8.2.1

Table 8.2.1: Activation functions at a glance.
| Name | Output range | Typical role and notes |
|---|---|---|
| Sigmoid | 0 to 1 | output for binary classification; saturates |
| tanh | −1 to 1 | centred on zero; saturates; common in recurrent nets |
| ReLU | 0 upwards | default for hidden layers; fast and simple |
| Leaky ReLU | all values | small slope for negatives avoids “dead” units |
| Softmax | 0 to 1, sums to 1 | output layer for multiclass classification |

## [141] text | p.40 | 8.3 How Networks Learn | 

Forward pass. The forward pass is the computation of a network’s output from an input: each layer in turn receives the previous layer’s outputs, forms weighted sums, applies its activation function, and passes the results on.
Definition 8.3.1 (Back-propagation) . Back-propagation is the algorithm that works out how much each weight in a network contributed to the error, so that every weight can be adjusted in the right direction. It sends an error signal backwards from the output layer through the network, applying the chain rule of calculus layer by layer, and costs only about twice as much as a forward pass.
Epoch. An epoch is one complete pass through the entire training set. Networks are typically trained for many epochs, with the data reshuffled before each one.
Batch size. The batch size is the number of training examples used to compute each weight update. Small batches give noisy but frequent updates; large batches give smoother but more expensive ones.

## [142] text | p.40 | 8.3 How Networks Learn | 

Batch size. The batch size is the number of training examples used to compute each weight update. Small batches give noisy but frequent updates; large batches give smoother but more expensive ones.
Worked Example: One training step in words A network predicts a house is worth $250 000; it sold for $230 000. The forward pass produced this prediction. The loss records an error of $20 000. Back-propagation then traces the error backwards: the output weights that pushed the prediction up are told to shrink slightly, and the hidden units that fed them are told how they, in turn, should change. After the update, the same house would be predicted a little closer to its true price. Repeating this over millions of examples is how a network learns.

## [143] text | p.40 | 8.4 Training Networks Well | 

Weight initialisation. Weight initialisation is the choice of starting values for a network’s weights. They must be small, random and appropriately scaled to the size of each layer, so that units begin by learning different things and signals neither explode nor fade as they pass through the layers.
Vanishing and exploding gradients. Vanishing gradients occur when learning signals become so small as they travel backwards through many layers that the early layers barely learn. Exploding gradients are the opposite problem, where signals grow uncontrollably. Careful initialisation, ReLU activations, normalisation and residual connections all help.

## [144] text | p.41 | 8.4 Training Networks Well | 

Batch normalisation. Batch normalisation rescales the values flowing through a layer so that they have a consistent average and spread within each mini-batch. It stabilises and speeds up training of deep networks.
Residual connection. A residual (or skip ) connection adds a layer’s input directly to its output, so that the layer only needs to learn a correction. Residual connections make it possible to train networks with hundreds of layers.
Definition 8.4.1 (Dropout) . Dropout is a regularisation technique that randomly switches off a fraction of the units during each training step, forcing the network not to rely on any single unit. All units are used when making predictions.
Data augmentation. Data augmentation creates additional training examples by applying realistic transformations to existing ones—flipping, cropping or recolouring images, or adding noise to audio—so that the model learns to ignore variations that do not change the correct answer.

## [145] text | p.41 | 8.5 Specialised Architectures | 

Convolutional neural network. A convolutional neural network (CNN) slides small learned filters across an image, detecting the same local pattern wherever it appears. Sharing filters across positions makes CNNs efficient and naturally suited to images, video and other grid-like data.
Recurrent neural network. A recurrent neural network (RNN) processes a sequence one element at a time while carrying forward an internal memory of what it has seen. Variants such as LSTMs and GRUs were long the standard for text, speech and time series.
Definition 8.5.1 (Attention and the transformer) . Attention is a mechanism that lets each element of a sequence directly weigh the relevance of every other element when computing its representation. The transformer is an architecture built almost entirely from attention layers; it underlies most modern language models and is increasingly used for images and audio.

## [146] text | p.41 | 8.5 Specialised Architectures | 

Inductive bias. The inductive bias of a model is the set of built-in assumptions that guide it towards certain solutions—for example, a CNN’s assumption that nearby pixels are related and that a pattern means the same thing wherever it appears.
Chapter Summary
• Neurons compute weighted sums followed by activations; layers of neurons form networks.
• Hidden layers and nonlinear activations allow networks to learn complex patterns.
• Back-propagation efficiently assigns responsibility for errors to every weight.
• Initialisation, normalisation, residual connections and regularisation make deep networks trainable and reliable.

## [147] text | p.42 | 8.5 Specialised Architectures | 

Exercises
8.1 Explain why a network without activation functions is no more powerful than linear regression.
8.2 Why must initial weights be random rather than all equal?
8.3 Suggest two data augmentations suitable for photographs of handwritten digits, and one that would be harmful.
8.4 Which architecture would you choose for classifying medical images, and why?

## [148] text | p.43 | 9 Unsupervised Learning | 

Most of the world’s data carry no labels. Unsupervised learning looks for structure in the inputs alone: natural groupings, compact descriptions, and unusual cases. These methods are used to explore data, compress it, visualise it and prepare it for supervised models.

## [149] text | p.43 | 9.1 Clustering | 

Definition 9.1.1 (Clustering) . Clustering is the task of dividing a set of examples into groups, called clusters , so that examples within the same cluster are more similar to one another than to examples in other clusters.
Centroid. A centroid is the average position of all examples in a cluster—its centre of mass. It serves as the cluster’s representative or prototype.
Definition 9.1.2 ( k-means clustering) . k-means is a clustering method that partitions the data into a chosen number, k , of clusters by alternating two steps: assign every example to its nearest centroid, then move each centroid to the average of the examples assigned to it. The steps repeat until the assignments stop changing.
Within-cluster sum of squares. The within-cluster sum of squares (also called inertia ) adds up the squared distance from every example to the centroid of its cluster. It measures how compact the clusters are and is the quantity k-means tries to minimise.

## [150] figure | p.43 | 9.1 Clustering | Figure 9.1.1

Figure 9.1.1: k-means with three clusters. Crosses mark the centroids after 1, 2 and 10 rounds; starting from a poor position, they quickly migrate to the true groups.
Description: Three panels of k-means with three clusters on the same 2-D data (grey cluster at the top, green cluster at the left, teal cluster at the bottom right). Black crosses mark the centroids. 'After 1 iteration': centroids are in poor positions (one near the grey cluster, one between the green and teal clusters, one outside the data at the bottom right). 'After 2 iterations': centroids have moved much closer to the cluster centres. 'After 10 iterations': each centroid sits at the centre of one of the three true groups. Starting from a poor position, the centroids quickly migrate to the true groups.
Text inside figure: After 1 iteration After 2 iterations After 10 iterations

## [151] text | p.43 | 9.1 Clustering | 

Local optimum and initialisation. k-means always settles down, but possibly at a local optimum —a reasonable but not the best grouping—depending on where the centroids start. The k-means++ initialisation spreads the starting centroids apart and greatly reduces this risk; running the algorithm several times and keeping the best result is standard practice.

## [152] text | p.44 | 9.1 Clustering | 

Elbow method and silhouette score. The elbow method plots the within-cluster sum of squares against the number of clusters and looks for the point where adding clusters stops giving large improvements. The silhouette score measures, for each example, how much closer it is to its own cluster than to the nearest other cluster; higher average silhouettes indicate better-separated clusters.
Worked Example: Segmenting customers A retailer describes each customer by scaled annual spend and scaled visit frequency, then runs k-means with three clusters. The result reveals three segments: frequent high spenders, occasional high spenders, and frequent low spenders. Each centroid summarises a typical customer of its segment and can guide a different marketing approach.

## [153] text | p.44 | 9.1 Clustering | 

Hierarchical clustering. Hierarchical clustering builds a tree of nested clusters, either by repeatedly merging the two closest groups ( agglomerative ) or by repeatedly splitting groups ( divisive ). Cutting the tree at different heights yields different numbers of clusters.
Density-based clustering. Density-based clustering , such as DBSCAN, defines clusters as regions where examples are densely packed, separated by sparser regions. It can find clusters of any shape and automatically labels isolated points as noise.

## [154] text | p.44 | 9.2 Gaussian Mixture Models | 

Mixture model. A mixture model describes data as coming from several distinct sources, called components , each with its own distribution. Every example is assumed to have been produced by one component, chosen at random according to fixed mixing proportions .
Definition 9.2.1 (Gaussian mixture model) . A Gaussian mixture model (GMM) is a mixture model in which each component is a Gaussian (bell-shaped) distribution with its own centre, spread and orientation. It can describe elliptical clusters of different sizes and gives each example a probability of belonging to each cluster.
Soft and hard assignment. A hard assignment places each example in exactly one cluster, as k-means does. A soft assignment instead gives each example a degree of membership in every cluster—for instance 70% in one and 30% in another—as a Gaussian mixture does. These membership probabilities are called responsibilities .

## [155] text | p.44 | 9.2 Gaussian Mixture Models | 

Definition 9.2.2 (Expectation–maximisation) . Expectation–maximisation (EM) is the algo- rithm used to fit mixture models. It alternates between estimating how responsible each component is for each example (the expectation step) and re-estimating each component’s centre, spread and proportion from the examples weighted by those responsibilities (the maximisation step). Each round improves the fit until it stabilises.

## [156] text | p.44 | 9.3 Dimensionality Reduction | 

Dimensionality reduction. Dimensionality reduction is the process of representing data with fewer features while preserving as much of the important information as possible. It aids

## [157] text | p.45 | 9.3 Dimensionality Reduction | 

visualisation, speeds up learning, reduces noise and helps to counter the curse of dimension- ality.
Definition 9.3.1 (Principal component analysis) . Principal component analysis (PCA) finds new, uncorrelated axes—the principal components —ordered by how much of the data’s variation lies along each. Keeping only the first few components gives a compact descrip- tion of the data that retains most of its variation.
Principal component. A principal component is a direction in feature space. The first is the direction along which the data vary most; each later one is the direction of greatest remaining variation that is perpendicular to all earlier ones (Figure 9.3.1, left).
Explained variance. The explained variance of a principal component is the share of the data’s total variation that lies along it. A scree plot displays these shares in order and helps decide how many components to keep (Figure 9.3.1, right).
x 2
0 10 20 30 40 50 60 Component

## [158] figure | p.45 | 9.3 Dimensionality Reduction | Figure 9.3.1

Figure 9.3.1: Left: the two principal directions of correlated two-dimensional data. Right: explained variance for small images of handwritten digits; about 20 of the 64 components retain 90% of the variation.
Description: Two panels. Left, 'Principal directions': scatter of correlated two-dimensional data (x1 from -4 to 6, x2 from -2 to 4) stretched along the diagonal; two red arrows from the centre: PC1, long, along the direction of greatest variation (up-right diagonal), and PC2, short and perpendicular to PC1. Right, 'Scree plot (8x8 digit images)': x axis 'Component' 0 to 60, y axis 'Explained variance ratio' 0.0 to 1.0. Blue bars 'Individual' start at about 0.12 and drop quickly towards 0. Orange line 'Cumulative' rises steeply to 1.0; a dotted horizontal line at 0.9 is crossed at about 20 components - about 20 of the 64 components retain 90% of the variation.
Text inside figure: Scree plot (8×8 digit images) | Principal directions | 1.0 | 4 | Explained variance ratio | 0.8 | 2 | 0.6 | 0 | PC2 | 0.4 | −2 | PC1 | 0.2 | Cumulative Individual | 0.0 | −4 −2 0 2 4 6 x 1

## [159] text | p.45 | 9.3 Dimensionality Reduction | 

Worked Example: Compressing images Each small image of a handwritten digit is described by 64 pixel values. PCA shows that about 20 principal components account for 90% of the variation across the images. Replacing the 64 raw pixels with these 20 components shrinks the data by two-thirds, removes much of the pixel noise, and usually leaves classification accuracy almost unchanged.
Reconstruction error. Reconstruction error is the difference between the original data and the approximation rebuilt from a reduced representation. Keeping more components lowers it; the goal is to find the smallest representation whose reconstruction error is acceptable.
Nonlinear embedding. A nonlinear embedding , produced by methods such as t-SNE and UMAP, maps high-dimensional data to two or three dimensions while trying to keep similar examples close together. These methods are excellent for visualising clusters but distort global distances, so they are used for exploration rather than as model inputs.

## [160] text | p.46 | 9.3 Dimensionality Reduction | 

Autoencoder. An autoencoder is a neural network trained to reproduce its input at its out- put after squeezing it through a narrow hidden layer. The narrow layer learns a compact, nonlinear representation of the data, making autoencoders a flexible generalisation of PCA.
Anomaly detection. Anomaly detection is the task of identifying examples that differ markedly from the bulk of the data—fraudulent transactions, faulty sensors, unusual network traffic. Unsupervised methods flag points that lie far from every cluster, in low-density regions, or with large reconstruction error.

## [161] table | p.46 | 9.3 Dimensionality Reduction | Table 9.3.1

Table 9.3.1: Summary of the unsupervised methods in this chapter.
| Method | Output | How it is fitted | Main choice |
|---|---|---|---|
| k-means | one cluster per example | assign–update rounds | number of clusters |
| Gaussian mixture | membership probabilities | expectation–maximisation | number and shape of components |
| DBSCAN | clusters of any shape, plus noise | density search | neighbourhood size |
| PCA | compact coordinates | eigendecomposition | number of components |
| Autoencoder | learned compact code | back-propagation | size of the bottleneck |

## [162] text | p.46 | 9.3 Dimensionality Reduction | 

Chapter Summary
• Clustering groups similar examples; k-means is simple and fast but assumes com- pact, round clusters.
• Gaussian mixtures give soft, elliptical clusters and are fitted by expectation– maximisation.
• PCA keeps the directions of greatest variation and is the standard linear dimension- ality reduction.
• Scale features before any distance- or variance-based method.
Exercises
9.1 Why can the within-cluster sum of squares not be used on its own to choose the number of clusters?
9.2 Explain why k-means fails on two concentric rings of points, and name a method that succeeds.
9.3 A PCA scree plot shows the first two components explain 95% of the variation. What does this suggest about the data?
9.4 Describe how PCA followed by logistic regression should be set up to avoid leaking information from the test set.

## [163] table | p.47 | A.1 Algorithm Selection Guide | Table A.1.1

Table A.1.1: A practical guide to the algorithms in this book.
| Algorithm | Interpretability | Needs scaling | Scales to big data | Best suited for |
|---|---|---|---|---|
| Linear / logistic regression | high | yes | yes | baselines, explanation, many sparse features |
| k-nearest neighbours | medium | yes | slow | small, low-dimensional data |
| Naïve Bayes | medium | no | yes | text classification |
| Decision tree | high | no | yes | readable rules, mixed feature types |
| Random forest | medium | no | yes | robust default for tables |
| Gradient boosting | low | no | yes | highest accuracy on tables |
| Kernel SVM | low | yes | slow | medium-sized, high-dimensional data |
| Neural network | low | yes | yes | images, audio, text, very large data |

## [164] text | p.47 | A.2 Project Checklist | 

Baseline. A baseline is the simplest reasonable model for a task—such as always predicting the average value or the most common class. It gives later, more sophisticated models a reference point against which genuine improvement can be judged.
1. State the prediction target, the decision it supports, and the measure that reflects success.
2. Build a trivial baseline so that later results have context.
3. Split data into training, validation and test sets before exploration that could guide modelling; respect time order and grouping.
4. Clean data, handle missing values and encode categories, fitting every transformation on training data only.
5. Start with a simple, interpretable model; add complexity only when validation results justify it.
6. Tune hyperparameters with cross-validation or a validation set.

## [165] text | p.48 | A.2 Project Checklist | 

7. Compare training and validation error to diagnose underfitting and overfitting.
8. Inspect errors by hand: which examples fail, and why?
9. Evaluate the final model once on the test set and report the uncertainty of the estimate.
10. After deployment, monitor inputs and performance for drift, and plan for retraining.

## [166] text | p.48 | A.3 Responsible Machine Learning | 

Definition A.3.1 (Algorithmic bias) . Algorithmic bias is systematic unfairness in a model’s outcomes towards particular groups of people, typically inherited from historical patterns in the training data or from features that act as proxies for sensitive attributes such as gender or ethnicity.
Interpretability. Interpretability is the degree to which a person can understand why a model made a particular prediction. Inherently interpretable models, such as small trees and linear models, can be read directly; complex models are explained after the fact with tools such as feature-importance scores and example-based explanations.
Reproducibility. Reproducibility is the ability to obtain the same results by repeating an experiment with the same data, code and settings. It requires recording data versions, random seeds, software versions and every hyperparameter.

## [167] text | p.48 | A.4 Further Reading | 

Readers who wish to go further, particularly into the mathematics behind the methods, may consult: • G. James, D. Witten, T. Hastie and R. Tibshirani, An Introduction to Statistical Learning , Springer — an accessible, practical next step.
• T. Hastie, R. Tibshirani and J. Friedman, The Elements of Statistical Learning , 2nd ed., Springer, 2009 — the statistical view in depth.
• C. M. Bishop, Pattern Recognition and Machine Learning , Springer, 2006 — a thorough probabilistic treatment.
• K. P. Murphy, Probabilistic Machine Learning: An Introduction , MIT Press, 2022 — a modern, comprehensive reference.
• I. Goodfellow, Y. Bengio and A. Courville, Deep Learning , MIT Press, 2016 — foundations of neural networks.
• S. Marsland, Machine Learning: An Algorithmic Perspective , 2nd ed., CRC Press, 2014 — an algorithm-centred introduction with Python code.

