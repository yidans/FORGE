# Clean Project Structure

## 🎯 Core Files (Essential)

### **Main Scripts:**
- `consolidated_llm_specification_generator.R` - Main LLM specification generator with diagnostics
- `consolidated_diagnostics_and_formulas.R` - Network diagnostics and ERGM formula generation
- `consolidated_guardrails.R` - Complete guardrail system for ERGM specifications

### **Supporting Scripts:**
- `benchmark_datasets.R` - Dataset loading and management
- `r_python_interface_clean.R` - R-Python interface for LLM calls
- `llm_api_client_clean.py` - Python LLM API client
- `methods_implementation.R` - M4-M7 method implementations
- `improved_m7_method.R` - Enhanced M7 iterative method
- `load_caltech_data.R` - Caltech 36 data loading
- `generate_all_libraries.R` - ERGM library generation

### **Data Files:**
- `ergm_libraries_all_networks.rds` - Generated ERGM term libraries
- `network_diagnostics_all.rds` - Computed network diagnostics
- `enhanced_llm_ergm_specifications.rds` - Generated specifications
- `ergm_formulas_with_parameters.rds` - Final ERGM formulas

## 📊 Documentation Files

### **Main Reports:**
- `README.md` - Project overview and setup
- `DETAILED_APPROACH_PAPER.md` - Comprehensive methodology
- `ENHANCED_DIAGNOSTIC_SPECIFICATIONS_REPORT.md` - Results summary

### **Supporting Documentation:**
- `EXECUTION_GUIDE.md` - How to run experiments
- `FINAL_NETWORK_ATTRIBUTES_REPORT.md` - Network attribute analysis
- `NETWORK_DIAGNOSTICS_REPORT.md` - Diagnostic analysis
- `GENERATED_ERGM_LIBRARIES_SUMMARY.md` - Library generation results

## 🚀 Quick Start

1. **Generate Libraries:** `Rscript generate_all_libraries.R`
2. **Compute Diagnostics:** `Rscript consolidated_diagnostics_and_formulas.R`
3. **Generate Specifications:** `Rscript consolidated_llm_specification_generator.R`

## 🎯 Key Features

- **Diagnostic-Informed:** Uses network diagnostics d(y) for term selection
- **Library Enforcement:** All terms must come from admissible library L*
- **Guardrail Compliance:** Comprehensive validation system
- **Parameter Specification:** Proper parameters for curved terms
- **Clean Architecture:** Consolidated, maintainable codebase

