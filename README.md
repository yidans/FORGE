# LLM-Guided ERGM Specification: Faux Mesa High Benchmark Study

This repository implements a comprehensive experimental framework for comparing LLM-guided ERGM specification methods against traditional baselines. The study addresses three key research questions using the Faux Mesa High network dataset.

## Research Questions

1. **RQ1**: Do LLM-suggested specifications improve ERGM fit and prediction compared to non-LLM baselines?
2. **RQ2**: Which LLM prompting style (one-shot, few-shot, refinement loop) gives better models?
3. **RQ3**: Do the final theory statements match known mechanisms (homophily, closure, popularity)?

## Experimental Design

### Benchmark Datasets
- **Primary**: Faux Mesa High (undirected, ~200 nodes) - synthetic high school network
- **Extended**: Faux Dixon/Magnolia, Krackhardt Managers, Kapferer Tailor Shop, Sampson Monastery
- **Organizational**: Lazega Lawyers (directed, 71 nodes) - law firm multiplex network
- **Attributes**: Grade, Race, Sex (school); Age, Tenure, Level (organizational); Practice, Status (legal)
- **Evaluation**: 20% edge holdout + equal non-edges across 20 seeds per dataset

### Methods (M4-M7)

#### LLM Methods for ERGM Specification
- **M4**: One-shot (fixed K=4) - Instruct LLM to pick exactly 4 terms from library (must include edges)
- **M5**: Few-shot (fixed K=4, with example) - Same as M4 but includes a worked example first
- **M6**: Unconstrained K - Instruct LLM to select any terms from library that it judges useful (K ∈ [3,8])
- **M7**: Iterative - Begin with simple baseline (edges) and progressively refine over several rounds

#### Method Naming Convention
All methods return standardized names: `M4_OneShot`, `M5_FewShot`, `M6_Unconstrained`, `M7_Iterative`

### Evaluation Metrics
- **Primary**: AUPRC (Area Under Precision-Recall Curve)
- **Secondary**: AUROC, AIC, BIC, EBIC
- **Model Quality**: GOF distance, convergence rate

## File Structure

```
ERGM/
├── README.md                     # This file
├── benchmark_datasets.R          # Multi-dataset benchmark framework
├── methods_implementation.R      # Methods M4-M7 implementation
├── method_m7_iterative_loop.R   # Enhanced M7 iterative method
├── improved_m7_method.R         # Optimized M7 with better strategy
├── r_python_interface_clean.R   # Clean R-Python LLM interface
├── llm_api_client_clean.py      # Clean Python LLM client
├── llm_config.py                # LLM configuration and settings
├── compare_models.R             # Model comparison script
├── test_enhanced_m7.R           # Enhanced M7 testing
└── 5.19/                        # Research papers and literature
```

## Quick Start

### 1. Explore Benchmark Datasets
```r
# Load benchmark framework
source("benchmark_datasets.R")

# View all available datasets
print_benchmark_summary()

# Load a specific dataset
dataset_result <- load_benchmark_dataset("faux_mesa")
network_obj <- dataset_result$network
```

### 2. Run Single Dataset Experiment
```r
# Load required methods
source("methods_implementation.R")
source("method_m7_iterative_loop.R")
source("improved_m7_method.R")

# Run comparison on single dataset
source("compare_models.R")
```

### 3. Run Multi-Dataset Experiment
```r
# Run experiments across multiple benchmark datasets
results <- run_multi_dataset_experiment(
  dataset_names = c("faux_mesa", "faux_dixon", "krackhardt"),
  methods = c("M4_OneShot", "M5_FewShot", "M6_Unconstrained", "M7_Iterative"),
  seeds = 1:5
)

# Analyze results
summary <- analyze_multi_dataset_results(results)
```

### 3. Generate Publication Materials
```r
# Load visualization functions
source("visualization.R")

# Create all figures
figures <- create_all_figures(experiment_results)

# Print summary statistics
print_publication_summary(experiment_results)

# Create results tables
results_table <- create_results_table(experiment_results, "faux_mesa_results")
```

## Key Features

### Robust Evaluation
- **Holdout Validation**: 20% edge holdout with matched non-edges
- **Multiple Seeds**: 20 different train/test splits for statistical reliability
- **Comprehensive Metrics**: AUPRC, AUROC, AIC/BIC, GOF assessment
- **Error Handling**: Graceful failure handling with fallback models

### LLM Integration
- **Modular Design**: Easy to swap LLM providers (OpenAI, Anthropic, etc.)
- **Prompt Engineering**: Systematic prompts for different strategies
- **Response Parsing**: Robust JSON parsing with fallback mechanisms
- **Guardrails**: Automatic constraint checking for valid specifications

### Fair Comparison
- **Standardized Interface**: All methods use same evaluation pipeline
- **Controlled Complexity**: Fixed K=4 for primary comparison
- **Budget Controls**: Equivalent computational budgets across methods
- **Statistical Testing**: Paired comparisons with appropriate tests

## Expected Outputs

### Tables
1. **Table 1**: Dataset summary (nodes, edges, density, attributes)
2. **Table 2**: Fixed-K results (AUPRC, AUROC, AIC; mean ± SD)
3. **Table 3**: Variable-K results (EBIC, AUPRC)

### Figures
1. **Figure 1**: AUPRC bars for all fixed-K methods
2. **Figure 2**: GOF panels for top 3 methods  
3. **Figure 3**: Term inclusion frequency + ablation analysis

### Analysis
- Method ranking by performance
- Statistical significance testing
- Term selection frequency analysis
- Computational efficiency comparison

## Implementation Notes

### Current Status
- ✅ Complete experimental framework (M1-M15)
- ✅ Evaluation pipeline with all metrics
- ✅ Visualization and reporting functions
- ⚠️ Mock LLM calls (replace with actual API)
- ⚠️ Simplified change statistics in M14 (implement full version)

### Next Steps
1. **LLM Integration**: Replace mock calls with actual API integration
2. **Full Validation**: Run complete experiment and validate results
3. **Performance Optimization**: Parallelize methods for faster execution
4. **Extended Analysis**: Add bootstrap confidence intervals

### Dependencies
```r
# Required R packages
install.packages(c(
  "statnet", "ergm", "network",     # ERGM modeling
  "pROC", "PRROC",                  # ROC/PR curves  
  "glmnet",                         # L1 regularization
  "jsonlite",                       # JSON parsing
  "ggplot2", "dplyr", "tidyr",      # Visualization
  "gridExtra"                       # Plot arrangement
))
```

## Customization

### Adding New Methods
1. Implement method function in appropriate file
2. Add to method dispatcher in `run_experiment.R`
3. Update `ALL_METHODS` list
4. Test with `demo_test.R`

### Changing Evaluation Metrics
1. Modify `evaluate_model()` function
2. Update results storage structure
3. Adjust analysis and visualization functions

### Using Different Networks
1. Replace `faux.mesa.high` with your network
2. Update `ALLOWED_TERMS` for your context
3. Modify `check_guardrails()` as needed
4. Adjust attribute references in methods

## Citation

If you use this framework, please cite:

```bibtex
@article{llm_ergm_2025,
  title={LLM-Guided ERGM Specification: A Systematic Comparison of Prompting Strategies},
  author={[Your Name]},
  journal={[Target Journal]},
  year={2025}
}
```

## Contact

For questions or issues, please contact [your email] or open an issue in the repository.
