# 🚀 ERGM LLM Project - Execution Guide

## 📁 **CLEAN PROJECT STRUCTURE**

### **🎯 Core Files (Keep These):**
- `README.md` - Project overview and documentation
- `benchmark_datasets.R` - Dataset loading and management
- `run_full_diagnostic_enhanced_experiment.R` - Main experiment runner
- `run_multi_benchmark.R` - Multi-dataset benchmark orchestrator
- `llm_api_client_clean.py` - Python LLM API client
- `llm_config.py` - LLM configuration and settings
- `r_python_interface_clean.R` - R-Python bridge
- `methods_implementation.R` - LLM methods M4-M7
- `method_m7_iterative_loop.R` - M7 iterative method
- `improved_m7_method.R` - Enhanced M7 method

### **📊 Results & Documentation:**
- `diagnostic_enhanced_llm_results.rds` - **MAIN RESULTS** (75 successful experiments)
- `MULTI_LLM_SPECIFICATIONS.md` - Human-readable specifications
- `LLM_ERGM_Test_Results.md` - Test results documentation
- `BENCHMARK_LITERATURE.md` - Dataset citations

---

## 🎯 **HOW TO EXECUTE THE PROJECT**

### **📋 Prerequisites:**
```bash
# Install required R packages
Rscript -e "install.packages(c('ergm', 'network', 'sna', 'reticulate', 'jsonlite'))"

# Install required Python packages
pip install requests openai
```

### **🔑 Set API Key:**
```bash
# Set your OpenRouter API key
export OPENROUTER_API_KEY="your-api-key-here"
```

---

## 🚀 **EXECUTION COMMANDS**

### **1. 🏃‍♂️ Run Full Diagnostic-Enhanced Experiments**
```bash
# Run the complete LLM-ERGM experiment (5 datasets × 5 models × 3 methods = 75 experiments)
Rscript run_full_diagnostic_enhanced_experiment.R
```
**What it does:**
- Loads 5 benchmark datasets (Faux Mesa, Faux Dixon, Faux Magnolia, Kapferer, Lazega)
- Computes network diagnostics for each dataset
- Runs M4, M5, M6 methods across 5 LLM models
- Generates ERGM specifications with diagnostic-enhanced prompts
- Saves results to `diagnostic_enhanced_llm_results.rds`

### **2. 📊 Explore Benchmark Datasets**
```bash
# Load and explore available datasets
Rscript -e "
source('benchmark_datasets.R')
print_benchmark_summary()
"
```

### **3. 🔍 Load Specific Dataset**
```bash
# Load a specific dataset (e.g., Faux Mesa)
Rscript -e "
source('benchmark_datasets.R')
dataset <- load_benchmark_dataset('faux_mesa')
print(paste('Nodes:', network.size(dataset\$network)))
print(paste('Edges:', network.edgecount(dataset\$network)))
"
```

### **4. 📈 Run Multi-Dataset Benchmark**
```bash
# Run experiments across multiple datasets
Rscript run_multi_benchmark.R
```

### **5. 📋 View Results**
```bash
# Load and analyze results
Rscript -e "
results <- readRDS('diagnostic_enhanced_llm_results.rds')
cat('Models:', paste(names(results), collapse = ', '), '\n')
cat('Datasets:', paste(names(results[[1]]), collapse = ', '), '\n')
cat('Methods:', paste(names(results[[1]][[1]]), collapse = ', '), '\n')
"
```

---

## 📊 **EXPECTED OUTPUTS**

### **✅ Successful Execution Will Produce:**
1. **`diagnostic_enhanced_llm_results.rds`** - Complete experiment results
2. **Console output** showing:
   - Dataset loading confirmations
   - LLM API calls and responses
   - ERGM specifications for each model/dataset/method
   - Success/failure rates
   - Final summary statistics

### **📈 Sample Output:**
```
🤖 GPT-4o Mini
=====================================

📊 FAUX_MESA
-----------------------------------------
M4: ✅ edges + nodematch("Grade") + nodematch("Sex") + gwesp(0.5, fixed=TRUE)
   📊 4 terms, edges: ✅
M5: ✅ edges + nodematch("Grade") + nodematch("Race") + degree(1)
   📊 4 terms, edges: ✅
M6: ✅ edges + nodematch("Grade") + nodematch("Sex") + triangle
   📊 4 terms, edges: ✅

🎯 EXPERIMENTS COMPLETED!
Successful: 75/75 (100.0%)
```

---

## 🔧 **TROUBLESHOOTING**

### **❌ Common Issues:**

1. **API Key Not Set:**
   ```bash
   export OPENROUTER_API_KEY="your-key-here"
   ```

2. **Missing R Packages:**
   ```bash
   Rscript -e "install.packages(c('ergm', 'network', 'sna', 'reticulate', 'jsonlite'))"
   ```

3. **Python Interface Issues:**
   ```bash
   Rscript -e "
   library(reticulate)
   py_config()
   "
   ```

4. **Network Package Conflicts:**
   - The script handles igraph/network conflicts automatically
   - Uses explicit package prefixes (e.g., `network::is.directed()`)

---

## 📚 **KEY RESULTS**

### **🎯 Main Achievement:**
- **75/75 successful experiments** (100% success rate)
- **5 LLM models**: GPT-4o Mini, Claude 3.5 Sonnet, GPT-4o, Gemini Pro 1.5, Llama 3.1 70B
- **5 datasets**: Faux Mesa (205 nodes), Faux Dixon (248 nodes), Faux Magnolia (1461 nodes), Kapferer (39 nodes), Lazega (71 nodes)
- **3 methods**: M4 (One-shot), M5 (Few-shot), M6 (Unconstrained)
- **Diagnostic-enhanced prompts** with network statistics

### **📊 What You Get:**
- Complete ERGM specifications for each experiment
- Network diagnostics (density, assortativity, clustering)
- Raw LLM responses for analysis
- Theoretically grounded model choices
- Ready-to-fit ERGM formulas

---

## 🎯 **NEXT STEPS**

1. **Fit ERGMs:** Use the generated specifications to fit actual ERGM models
2. **Compare Performance:** Analyze AIC/BIC across methods and datasets
3. **Validate Results:** Test the quality of LLM-generated specifications
4. **Extend Experiments:** Add more datasets or LLM models
5. **Publish Results:** Document findings for academic publication

---

**🚀 Ready to run? Start with: `Rscript run_full_diagnostic_enhanced_experiment.R`**
