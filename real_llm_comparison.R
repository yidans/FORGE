#!/usr/bin/env Rscript
# =============================================================================
# REAL LLM COMPARISON FOR ERGM SPECIFICATION GENERATION
# =============================================================================
# This script makes actual API calls to different LLM models to generate
# ERGM specifications and compares their performance.

# Load required libraries
library(statnet)
library(ergm)
library(sna)
library(jsonlite)

# Source required scripts
source("benchmark_datasets.R")
source("consolidated_guardrails.R")
source("consolidated_diagnostics_and_formulas.R")
source("consolidated_llm_specification_generator.R")
source("r_python_interface_clean.R")

# =============================================================================
# CONFIGURATION
# =============================================================================

# LLM Models to test (excluding GPT-4o Mini as requested)
LLM_MODELS <- c(
  "anthropic/claude-3.5-sonnet",
  "openai/gpt-4o", 
  "google/gemini-pro-1.5",
  "meta-llama/llama-3.1-70b-instruct"
)

# Datasets to test (focusing on smaller ones for efficiency)
DATASETS <- c("faux_mesa", "faux_dixon", "krackhardt", "lazega")

# Methods to test
METHODS <- c("M4_OneShot", "M5_FewShot", "M6_Unconstrained")

# =============================================================================
# FUNCTIONS
# =============================================================================

generate_llm_specification <- function(dataset_name, llm_model, method_name, seed = 12345) {
  cat(sprintf("\n🤖 Generating specification: %s + %s + %s\n", dataset_name, llm_model, method_name))
  cat(paste(rep("-", 60), collapse=""), "\n")
  
  # Load dataset
  dataset_result <- load_benchmark_dataset(dataset_name)
  if (is.null(dataset_result) || is.null(dataset_result$network)) {
    return(list(success = FALSE, error = paste("Failed to load dataset:", dataset_name)))
  }
  
  network_obj <- dataset_result$network
  metadata <- dataset_result$metadata
  
  cat(sprintf("✅ Loaded %s: %d nodes, %d edges, %s\n", 
              metadata$name, metadata$nodes, metadata$edges,
              ifelse(metadata$directed, "directed", "undirected")))
  
  # Load library terms
  library_file <- file.path(getwd(), sprintf("ergm_library_%s.rds", dataset_name))
  if (!file.exists(library_file)) {
    return(list(success = FALSE, error = paste("Library file not found:", library_file)))
  }
  library_terms <- readRDS(library_file)
  filtered_library <- filter_library_terms(library_terms)
  
  cat(sprintf("📚 Library loaded: %d terms\n", length(filtered_library)))
  
  # Compute network diagnostics
  diagnostics <- compute_network_diagnostics(network_obj)
  
  # Generate specification based on method
  tryCatch({
    if (method_name == "M4_OneShot") {
      # M4: One-shot generation with fixed K=4 terms
      result <- generate_enhanced_llm_specification(
        network_name = dataset_name,
        network_obj = network_obj,
        library_terms = filtered_library,
        diagnostics = diagnostics,
        model = llm_model,
        max_terms = 4
      )
    } else if (method_name == "M5_FewShot") {
      # M5: Few-shot generation with examples
      result <- generate_enhanced_llm_specification(
        network_name = dataset_name,
        network_obj = network_obj,
        library_terms = filtered_library,
        diagnostics = diagnostics,
        model = llm_model,
        max_terms = 4,
        few_shot = TRUE
      )
    } else if (method_name == "M6_Unconstrained") {
      # M6: Unconstrained K (3-8 terms)
      result <- generate_enhanced_llm_specification(
        network_name = dataset_name,
        network_obj = network_obj,
        library_terms = filtered_library,
        diagnostics = diagnostics,
        model = llm_model,
        max_terms = 8,
        min_terms = 3
      )
    } else {
      return(list(success = FALSE, error = paste("Unknown method:", method_name)))
    }
    
    if (!result$success) {
      return(result)
    }
    
    # Validate against guardrails
    guardrail_results <- check_all_guardrails(result$terms, network_obj, filtered_library)
    
    # Try to fit ERGM
    ergm_fit <- NULL
    convergence_status <- FALSE
    aic_value <- NA
    bic_value <- NA
    loglik_value <- NA
    
    tryCatch({
      formula_str <- paste("network_obj ~", paste(result$terms, collapse = " + "))
      formula <- as.formula(formula_str)
      ergm_fit <- ergm(formula, control = control.ergm(seed = seed))
      convergence_status <- ergm_fit$converged
      aic_value <- AIC(ergm_fit)
      bic_value <- BIC(ergm_fit)
      loglik_value <- logLik(ergm_fit)
      cat(sprintf("✅ ERGM fitted successfully: AIC=%.2f, BIC=%.2f, Converged=%s\n", 
                  aic_value, bic_value, convergence_status))
    }, error = function(e) {
      cat(sprintf("⚠️  ERGM fitting failed: %s\n", e$message))
    })
    
    # Compile results
    final_result <- list(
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
        terms = result$terms,
        formula = paste("network_obj ~", paste(result$terms, collapse = " + ")),
        term_count = length(result$terms)
      ),
      guardrails = guardrail_results,
      ergm_fit = list(
        converged = convergence_status,
        aic = aic_value,
        bic = bic_value,
        loglik = loglik_value
      ),
      timestamp = Sys.time()
    )
    
    cat(sprintf("✅ Success: %s terms, AIC=%.2f, Converged=%s\n",
                length(result$terms), aic_value, convergence_status))
    
    return(final_result)
    
  }, error = function(e) {
    cat(sprintf("❌ Error: %s\n", e$message))
    return(list(
      success = FALSE,
      dataset = dataset_name,
      llm_model = llm_model,
      method = method_name,
      error = e$message,
      timestamp = Sys.time()
    ))
  })
}

# =============================================================================
# MAIN EXECUTION
# =============================================================================

cat("🚀 STARTING REAL LLM COMPARISON\n")
cat("===============================\n")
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
      
      # Generate specification using real LLM
      result <- generate_llm_specification(dataset, llm_model, method, seed = 12345)
      
      # Store result
      evaluation_id <- sprintf("%s_%s_%s", dataset, llm_model, method)
      all_results[[evaluation_id]] <- result
      
      if (result$success && !is.null(result$ergm_fit) && !is.na(result$ergm_fit$aic)) {
        successful_count <- successful_count + 1
      }
      
      # Progress update
      if (evaluation_count %% 4 == 0) {
        cat(sprintf("\n📈 Progress: %d/%d completed, %d successful (%.1f%%)\n",
                    evaluation_count, length(DATASETS) * length(LLM_MODELS) * length(METHODS),
                    successful_count, 100 * successful_count / evaluation_count))
      }
      
      # Add delay between API calls to avoid rate limiting
      Sys.sleep(2)
    }
  }
}

# =============================================================================
# RESULTS ANALYSIS
# =============================================================================

cat("\n🎉 REAL LLM COMPARISON COMPLETED!\n")
cat("===================================\n")
cat(sprintf("📊 Total Evaluations: %d\n", evaluation_count))
cat(sprintf("✅ Successful: %d (%.1f%%)\n", successful_count, 100 * successful_count / evaluation_count))
cat(sprintf("❌ Failed: %d (%.1f%%)\n", evaluation_count - successful_count, 100 * (evaluation_count - successful_count) / evaluation_count))

# Save results
cat("\n💾 Saving results...\n")
saveRDS(all_results, "real_llm_comparison_results.rds")
cat("✅ Results saved to: real_llm_comparison_results.rds\n")

# Generate detailed analysis
cat("\n📊 DETAILED ANALYSIS BY LLM MODEL:\n")
cat("===================================\n")

# Analyze by LLM model
for (llm_model in LLM_MODELS) {
  model_results <- all_results[sapply(all_results, function(x) x$llm_model == llm_model)]
  model_successful <- sum(sapply(model_results, function(x) x$success && !is.null(x$ergm_fit) && !is.na(x$ergm_fit$aic)))
  
  cat(sprintf("\n🤖 %s:\n", toupper(llm_model)))
  cat(sprintf("   Total: %d, Successful: %d (%.1f%%)\n", 
              length(model_results), model_successful, 100 * model_successful / length(model_results)))
  
  # Show successful specifications
  successful_specs <- model_results[sapply(model_results, function(x) x$success && !is.null(x$ergm_fit) && !is.na(x$ergm_fit$aic))]
  if (length(successful_specs) > 0) {
    cat("   Successful specifications:\n")
    for (i in 1:min(3, length(successful_specs))) {
      spec <- successful_specs[[i]]
      cat(sprintf("     %s + %s: AIC=%.2f\n", 
                  spec$dataset, spec$method, spec$ergm_fit$aic))
    }
  }
}

# Analyze by method
cat("\n🔬 ANALYSIS BY METHOD:\n")
cat("======================\n")
for (method in METHODS) {
  method_results <- all_results[sapply(all_results, function(x) x$method == method)]
  method_successful <- sum(sapply(method_results, function(x) x$success && !is.null(x$ergm_fit) && !is.na(x$ergm_fit$aic)))
  
  cat(sprintf("\n%s:\n", method))
  cat(sprintf("   Total: %d, Successful: %d (%.1f%%)\n", 
              length(method_results), method_successful, 100 * method_successful / length(method_results)))
}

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
  timestamp = Sys.time()
)

writeLines(toJSON(summary_report, pretty = TRUE), "real_llm_comparison_summary.json")
cat("✅ Summary report saved to: real_llm_comparison_summary.json\n")

cat("\n🎯 NEXT STEPS:\n")
cat("==============\n")
cat("1. Load results: results <- readRDS('real_llm_comparison_results.rds')\n")
cat("2. Compare AIC/BIC values across different LLM models\n")
cat("3. Analyze convergence rates by model and method\n")
cat("4. Identify best-performing LLM for ERGM specification generation\n")

cat("\n🚀 Real LLM comparison completed successfully!\n")
