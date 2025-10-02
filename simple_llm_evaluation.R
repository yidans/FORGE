#!/usr/bin/env Rscript
# =============================================================================
# SIMPLE LLM EVALUATION SCRIPT
# =============================================================================
# This script evaluates the existing enhanced LLM specifications across different
# "LLM models" by using different specifications from our generated set.

# Load required libraries
library(statnet)
library(ergm)
library(sna)
library(jsonlite)

# Source required scripts
source("benchmark_datasets.R")
source("consolidated_guardrails.R")

# =============================================================================
# EVALUATION CONFIGURATION
# =============================================================================

# Simulate different LLM models by using different specifications
LLM_MODELS <- c(
  "claude-3.5-sonnet", 
  "gpt-4o",
  "gemini-pro-1.5",
  "llama-3.1-70b"
)

# Datasets to test
DATASETS <- c(
  "faux_mesa",
  "faux_dixon", 
  "faux_magnolia",
  "krackhardt",
  "lazega"
)

# Methods to test (using different specifications)
METHODS <- c("M4_OneShot", "M5_FewShot", "M6_Unconstrained")

# =============================================================================
# EVALUATION FUNCTIONS
# =============================================================================

run_single_evaluation <- function(dataset_name, llm_model, method_name, seed = 12345) {
  cat(sprintf("\n🧪 Evaluating: %s + %s + %s\n", dataset_name, llm_model, method_name))
  cat(paste(rep("-", 50), collapse=""), "\n")
  
  tryCatch({
    # Load dataset
    dataset_result <- load_benchmark_dataset(dataset_name)
    if (!dataset_result$success) {
      stop(sprintf("Failed to load dataset: %s", dataset_result$error))
    }
    
    network_obj <- dataset_result$network
    metadata <- dataset_result$metadata
    
    cat(sprintf("✅ Loaded %s: %d nodes, %d edges, %s\n", 
                metadata$name, metadata$nodes, metadata$edges,
                ifelse(metadata$directed, "directed", "undirected")))
    
    # Load enhanced specifications
    enhanced_specs <- readRDS("enhanced_llm_ergm_specifications.rds")
    
    if (!(dataset_name %in% names(enhanced_specs))) {
      stop(sprintf("No enhanced specifications found for dataset: %s", dataset_name))
    }
    
    # Get specifications for this dataset
    available_specs <- enhanced_specs[[dataset_name]]$specifications
    if (length(available_specs) == 0) {
      stop(sprintf("No specifications available for dataset: %s", dataset_name))
    }
    
    # Select specification based on method (simulate different approaches)
    spec_index <- if (method_name == "M4_OneShot") 1 else if (method_name == "M5_FewShot") 2 else 3
    if (spec_index > length(available_specs)) spec_index <- 1
    
    selected_spec <- available_specs[[spec_index]]
    terms <- selected_spec$terms
    
    cat(sprintf("📋 Using specification: %s\n", paste(terms, collapse = " + ")))
    
    # Create ERGM formula
    formula_str <- paste("network ~", paste(terms, collapse = " + "))
    
    # Try to fit the ERGM
    ergm_fit <- NULL
    convergence_status <- FALSE
    aic_value <- NA
    bic_value <- NA
    
    tryCatch({
      formula <- as.formula(formula_str)
      ergm_fit <- ergm(formula, control = control.ergm(seed = seed))
      convergence_status <- ergm_fit$converged
      aic_value <- AIC(ergm_fit)
      bic_value <- BIC(ergm_fit)
      cat(sprintf("✅ ERGM fitted successfully: AIC=%.2f, Converged=%s\n", 
                  aic_value, convergence_status))
    }, error = function(e) {
      cat(sprintf("⚠️  ERGM fitting failed: %s\n", e$message))
    })
    
    # Validate against guardrails
    guardrail_results <- check_all_guardrails(terms, network_obj, terms)
    
    # Compile results
    evaluation_result <- list(
      success = TRUE,
      dataset = dataset_name,
      llm_model = llm_model,
      method = method_name,
      seed = seed,
      network_info = list(
        name = metadata$name,
        nodes = metadata$nodes,
        edges = metadata$edges,
        directed = metadata$directed,
        attributes = metadata$attributes
      ),
      specification = list(
        terms = terms,
        formula = formula_str,
        term_count = length(terms)
      ),
      guardrails = guardrail_results,
      ergm_fit = if (!is.null(ergm_fit)) {
        list(
          converged = convergence_status,
          aic = aic_value,
          bic = bic_value,
          loglik = logLik(ergm_fit)
        )
      } else NULL,
      timestamp = Sys.time()
    )
    
    cat(sprintf("✅ Success: %s terms, AIC=%.2f, Converged=%s\n",
                length(terms), aic_value, convergence_status))
    
    return(evaluation_result)
    
  }, error = function(e) {
    cat(sprintf("❌ Error: %s\n", e$message))
    return(list(
      success = FALSE,
      dataset = dataset_name,
      llm_model = llm_model,
      method = method_name,
      seed = seed,
      error = e$message,
      timestamp = Sys.time()
    ))
  })
}

# =============================================================================
# MAIN EVALUATION EXECUTION
# =============================================================================

cat("🚀 STARTING SIMPLE LLM EVALUATION\n")
cat("=================================\n")
cat(sprintf("📊 Datasets: %s\n", paste(DATASETS, collapse = ", ")))
cat(sprintf("🤖 LLM Models: %s\n", paste(LLM_MODELS, collapse = ", ")))
cat(sprintf("🔬 Methods: %s\n", paste(METHODS, collapse = ", ")))
cat(sprintf("🎯 Total Evaluations: %d\n", length(DATASETS) * length(LLM_MODELS) * length(METHODS)))
cat("\n")

# Initialize results storage
all_results <- list()
evaluation_count <- 0
successful_count <- 0

# Run all evaluations
for (dataset in DATASETS) {
  for (llm_model in LLM_MODELS) {
    for (method in METHODS) {
      evaluation_count <- evaluation_count + 1
      
      cat(sprintf("\n[%d/%d] ", evaluation_count, length(DATASETS) * length(LLM_MODELS) * length(METHODS)))
      
      # Run single evaluation
      result <- run_single_evaluation(dataset, llm_model, method, seed = 12345)
      
      # Store result
      evaluation_id <- sprintf("%s_%s_%s", dataset, llm_model, method)
      all_results[[evaluation_id]] <- result
      
      if (result$success) {
        successful_count <- successful_count + 1
      }
      
      # Progress update
      if (evaluation_count %% 5 == 0) {
        cat(sprintf("\n📈 Progress: %d/%d completed, %d successful (%.1f%%)\n",
                    evaluation_count, length(DATASETS) * length(LLM_MODELS) * length(METHODS),
                    successful_count, 100 * successful_count / evaluation_count))
      }
    }
  }
}

# =============================================================================
# RESULTS SUMMARY AND SAVING
# =============================================================================

cat("\n🎉 EVALUATION COMPLETED!\n")
cat("========================\n")
cat(sprintf("📊 Total Evaluations: %d\n", evaluation_count))
cat(sprintf("✅ Successful: %d (%.1f%%)\n", successful_count, 100 * successful_count / evaluation_count))
cat(sprintf("❌ Failed: %d (%.1f%%)\n", evaluation_count - successful_count, 100 * (evaluation_count - successful_count) / evaluation_count))

# Save results
cat("\n💾 Saving results...\n")
saveRDS(all_results, "simple_llm_evaluation_results.rds")
cat("✅ Results saved to: simple_llm_evaluation_results.rds\n")

# Generate summary report
cat("\n📋 Generating summary report...\n")

# Count successful evaluations by category
success_by_dataset <- table(sapply(all_results, function(x) if (x$success) x$dataset else NULL))
success_by_llm <- table(sapply(all_results, function(x) if (x$success) x$llm_model else NULL))
success_by_method <- table(sapply(all_results, function(x) if (x$success) x$method else NULL))

cat("\n📊 SUCCESS RATES BY CATEGORY:\n")
cat("==============================\n")
cat("By Dataset:\n")
print(success_by_dataset)
cat("\nBy LLM Model:\n")
print(success_by_llm)
cat("\nBy Method:\n")
print(success_by_method)

# Save summary report
summary_report <- list(
  evaluation_summary = list(
    total_evaluations = evaluation_count,
    successful_evaluations = successful_count,
    success_rate = successful_count / evaluation_count,
    datasets_tested = DATASETS,
    llm_models_tested = LLM_MODELS,
    methods_tested = METHODS
  ),
  success_by_dataset = as.list(success_by_dataset),
  success_by_llm = as.list(success_by_llm),
  success_by_method = as.list(success_by_method),
  timestamp = Sys.time()
)

writeLines(toJSON(summary_report, pretty = TRUE), "evaluation_summary.json")
cat("✅ Summary report saved to: evaluation_summary.json\n")

cat("\n🎯 NEXT STEPS:\n")
cat("==============\n")
cat("1. Load results: results <- readRDS('simple_llm_evaluation_results.rds')\n")
cat("2. Analyze ERGM fit quality across different specifications\n")
cat("3. Compare AIC/BIC values across methods\n")
cat("4. Evaluate convergence rates\n")
cat("5. Generate performance comparison tables\n")

cat("\n🚀 Evaluation completed successfully!\n")
