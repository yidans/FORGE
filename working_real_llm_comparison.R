#!/usr/bin/env Rscript
# =============================================================================
# WORKING REAL LLM COMPARISON
# =============================================================================
# This script uses the existing working enhanced specification generation
# but tests it with different LLM models to compare their performance.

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

# LLM Models to test
LLM_MODELS <- c(
  "anthropic/claude-3.5-sonnet",
  "openai/gpt-4o", 
  "google/gemini-pro-1.5",
  "meta-llama/llama-3.1-70b-instruct"
)

# Datasets to test (focusing on smaller ones for efficiency)
DATASETS <- c("faux_mesa", "faux_dixon", "krackhardt", "lazega")

# =============================================================================
# FUNCTIONS
# =============================================================================

test_llm_model <- function(dataset_name, llm_model, seed = 12345) {
  cat(sprintf("\n🤖 Testing: %s + %s\n", dataset_name, llm_model))
  cat(paste(rep("-", 50), collapse=""), "\n")
  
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
  
  # Load library terms (using the working approach)
  library_file <- file.path(getwd(), sprintf("ergm_library_%s.rds", dataset_name))
  if (!file.exists(library_file)) {
    return(list(success = FALSE, error = paste("Library file not found:", library_file)))
  }
  
  library_data <- readRDS(library_file)
  if (is.list(library_data) && "content" %in% names(library_data)) {
    library_terms <- strsplit(library_data$content, ",\\s*")[[1]]
    library_terms <- trimws(library_terms)
  } else {
    library_terms <- library_data
  }
  
  # Filter out invalid terms
  filtered_library <- library_terms[!library_terms %in% c("TRUE", "Library_Generation", "openai/gpt-4o-mini", "triangles")]
  
  cat(sprintf("📚 Library loaded: %d terms\n", length(filtered_library)))
  
  # Compute network diagnostics (simplified)
  diagnostics <- list(
    nodes = metadata$nodes,
    edges = metadata$edges,
    density = metadata$edges / (metadata$nodes * (metadata$nodes - 1) / 2),
    isolates = sum(degree(network_obj) == 0),
    mean_degree = mean(degree(network_obj)),
    max_degree = max(degree(network_obj)),
    triangles = summary(network_obj ~ triangle),
    clustering = gtrans(network_obj, mode = "graph"),
    reciprocity = if (metadata$directed) grecip(network_obj, measure = "edgewise") else NA
  )
  
  # Generate specification using the working function
  tryCatch({
    result <- generate_enhanced_llm_specification(
      network_name = dataset_name,
      network_obj = network_obj,
      library_terms = filtered_library,
      diagnostics = diagnostics,
      model = llm_model
    )
    
    if (!result$success) {
      return(result)
    }
    
    # Try to fit ERGM with the first specification
    if (length(result$specifications) > 0) {
      first_spec <- result$specifications[[1]]
      terms <- first_spec$terms
      
      cat(sprintf("📋 Generated specification: %s\n", paste(terms, collapse = " + ")))
      
      # Try to fit ERGM
      ergm_fit <- NULL
      convergence_status <- FALSE
      aic_value <- NA
      bic_value <- NA
      loglik_value <- NA
      
      tryCatch({
        formula_str <- paste("network_obj ~", paste(terms, collapse = " + "))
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
        network_info = list(
          name = metadata$name,
          nodes = metadata$nodes,
          edges = metadata$edges,
          directed = metadata$directed
        ),
        specification = list(
          terms = terms,
          formula = paste("network_obj ~", paste(terms, collapse = " + ")),
          term_count = length(terms)
        ),
        ergm_fit = list(
          converged = convergence_status,
          aic = aic_value,
          bic = bic_value,
          loglik = loglik_value
        ),
        timestamp = Sys.time()
      )
      
      return(final_result)
    } else {
      return(list(success = FALSE, error = "No specifications generated"))
    }
    
  }, error = function(e) {
    cat(sprintf("❌ Error: %s\n", e$message))
    return(list(
      success = FALSE,
      dataset = dataset_name,
      llm_model = llm_model,
      error = e$message,
      timestamp = Sys.time()
    ))
  })
}

# =============================================================================
# MAIN EXECUTION
# =============================================================================

cat("🚀 STARTING WORKING REAL LLM COMPARISON\n")
cat("=======================================\n")
cat(sprintf("📊 Datasets: %s\n", paste(DATASETS, collapse = ", ")))
cat(sprintf("🤖 LLM Models: %s\n", paste(LLM_MODELS, collapse = ", ")))
cat(sprintf("🎯 Total Tests: %d\n", length(DATASETS) * length(LLM_MODELS)))
cat("\n")

# Initialize results storage
all_results <- list()
test_count <- 0
successful_count <- 0

# Run all tests
for (dataset in DATASETS) {
  for (llm_model in LLM_MODELS) {
    test_count <- test_count + 1
    
    cat(sprintf("\n[%d/%d] ", test_count, length(DATASETS) * length(LLM_MODELS)))
    
    # Test LLM model
    result <- test_llm_model(dataset, llm_model, seed = 12345)
    
    # Store result
    test_id <- sprintf("%s_%s", dataset, llm_model)
    all_results[[test_id]] <- result
    
    if (result$success && !is.null(result$ergm_fit) && !is.na(result$ergm_fit$aic)) {
      successful_count <- successful_count + 1
    }
    
    # Progress update
    if (test_count %% 4 == 0) {
      cat(sprintf("\n📈 Progress: %d/%d completed, %d successful (%.1f%%)\n",
                  test_count, length(DATASETS) * length(LLM_MODELS),
                  successful_count, 100 * successful_count / test_count))
    }
    
    # Add delay between API calls to avoid rate limiting
    Sys.sleep(3)
  }
}

# =============================================================================
# RESULTS ANALYSIS
# =============================================================================

cat("\n🎉 WORKING REAL LLM COMPARISON COMPLETED!\n")
cat("==========================================\n")
cat(sprintf("📊 Total Tests: %d\n", test_count))
cat(sprintf("✅ Successful: %d (%.1f%%)\n", successful_count, 100 * successful_count / test_count))
cat(sprintf("❌ Failed: %d (%.1f%%)\n", test_count - successful_count, 100 * (test_count - successful_count) / test_count))

# Save results
cat("\n💾 Saving results...\n")
saveRDS(all_results, "working_real_llm_comparison_results.rds")
cat("✅ Results saved to: working_real_llm_comparison_results.rds\n")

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
    for (i in 1:min(2, length(successful_specs))) {
      spec <- successful_specs[[i]]
      cat(sprintf("     %s: AIC=%.2f, Terms=%d\n", 
                  spec$dataset, spec$ergm_fit$aic, spec$specification$term_count))
    }
  }
}

# Save summary report
summary_report <- list(
  evaluation_summary = list(
    total_tests = test_count,
    successful_tests = successful_count,
    success_rate = successful_count / test_count,
    datasets_tested = DATASETS,
    llm_models_tested = LLM_MODELS
  ),
  timestamp = Sys.time()
)

writeLines(toJSON(summary_report, pretty = TRUE), "working_real_llm_comparison_summary.json")
cat("✅ Summary report saved to: working_real_llm_comparison_summary.json\n")

cat("\n🎯 NEXT STEPS:\n")
cat("==============\n")
cat("1. Load results: results <- readRDS('working_real_llm_comparison_results.rds')\n")
cat("2. Compare AIC/BIC values across different LLM models\n")
cat("3. Analyze convergence rates by model\n")
cat("4. Identify best-performing LLM for ERGM specification generation\n")

cat("\n🚀 Working real LLM comparison completed successfully!\n")
