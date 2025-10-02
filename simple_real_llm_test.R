#!/usr/bin/env Rscript
# =============================================================================
# SIMPLE REAL LLM TEST
# =============================================================================
# This script tests real LLM API calls with a single dataset to debug issues.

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
# SIMPLE TEST
# =============================================================================

cat("🧪 SIMPLE REAL LLM TEST\n")
cat("======================\n\n")

# Test with just Faux Mesa and one LLM model
dataset_name <- "faux_mesa"
llm_model <- "openai/gpt-4o"
method_name <- "M4_OneShot"

cat(sprintf("Testing: %s + %s + %s\n", dataset_name, llm_model, method_name))
cat(paste(rep("-", 50), collapse=""), "\n")

# Load dataset
dataset_result <- load_benchmark_dataset(dataset_name)
if (is.null(dataset_result) || is.null(dataset_result$network)) {
  stop("Failed to load dataset")
}

network_obj <- dataset_result$network
metadata <- dataset_result$metadata

cat(sprintf("✅ Loaded %s: %d nodes, %d edges, %s\n", 
            metadata$name, metadata$nodes, metadata$edges,
            ifelse(metadata$directed, "directed", "undirected")))

# Load library terms
library_file <- file.path(getwd(), sprintf("ergm_library_%s.rds", dataset_name))
if (!file.exists(library_file)) {
  stop("Library file not found")
}
library_data <- readRDS(library_file)

# Extract the actual terms from the library data structure
if (is.list(library_data) && "content" %in% names(library_data)) {
  library_terms <- strsplit(library_data$content, ",\\s*")[[1]]
  library_terms <- trimws(library_terms)  # Remove whitespace
} else {
  library_terms <- library_data
}

cat(sprintf("📚 Original library: %d terms\n", length(library_terms)))
cat("Library terms:", paste(library_terms, collapse = ", "), "\n")

# Use a simpler filtering approach
filtered_library <- library_terms[!library_terms %in% c("TRUE", "Library_Generation", "openai/gpt-4o-mini", "triangles")]
cat(sprintf("📚 Filtered library: %d terms\n", length(filtered_library)))
cat("Filtered terms:", paste(filtered_library, collapse = ", "), "\n")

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

cat("📊 Diagnostics computed\n")

# Test the LLM specification generation
cat("🤖 Calling LLM for specification generation...\n")

tryCatch({
  result <- generate_enhanced_llm_specification(
    network_name = dataset_name,
    network_obj = network_obj,
    library_terms = filtered_library,
    diagnostics = diagnostics,
    model = llm_model
  )
  
  if (result$success) {
    cat("✅ LLM specification generated successfully!\n")
    cat(sprintf("Terms: %s\n", paste(result$terms, collapse = " + ")))
    cat(sprintf("Formula: network ~ %s\n", paste(result$terms, collapse = " + ")))
    
    # Try to fit ERGM
    tryCatch({
      formula_str <- paste("network_obj ~", paste(result$terms, collapse = " + "))
      formula <- as.formula(formula_str)
      ergm_fit <- ergm(formula, control = control.ergm(seed = 12345))
      cat(sprintf("✅ ERGM fitted successfully: AIC=%.2f, Converged=%s\n", 
                  AIC(ergm_fit), ergm_fit$converged))
    }, error = function(e) {
      cat(sprintf("⚠️  ERGM fitting failed: %s\n", e$message))
    })
  } else {
    cat(sprintf("❌ LLM specification failed: %s\n", result$error))
  }
  
}, error = function(e) {
  cat(sprintf("❌ Error in LLM call: %s\n", e$message))
})

cat("\n🎯 Test completed!\n")
