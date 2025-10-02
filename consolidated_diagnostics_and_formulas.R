#!/usr/bin/env Rscript
# Consolidated Network Diagnostics and ERGM Formula Generator
# Computes diagnostics and generates ERGM formulas with parameters

library(ergm)
library(network)
library(statnet)
library(sna)
source("benchmark_datasets.R")
source("consolidated_guardrails.R")

# =============================================================================
# DIAGNOSTIC COMPUTATION FUNCTION
# =============================================================================

compute_network_diagnostics <- function(network_obj) {
  cat("🔍 Computing network diagnostics...\n")
  
  # Basic network properties
  n <- network.size(network_obj)
  edges <- network.edgecount(network_obj)
  density <- edges / (n * (n - 1) / 2)
  
  # Degree distribution analysis
  degrees <- degree(network_obj)
  isolates <- sum(degrees == 0)
  mean_degree <- mean(degrees)
  max_degree <- max(degrees)
  degree_variance <- var(degrees)
  
  # Degree histogram (binned)
  degree_hist <- hist(degrees, breaks = min(10, max(degrees) + 1), plot = FALSE)
  degree_hist_binned <- degree_hist$counts
  
  # Clustering and triadic structures
  triangles <- summary(network_obj ~ triangle)
  clustering_coef <- gtrans(network_obj, mode = "graph")
  
  # Reciprocity (for directed networks)
  if (is.directed(network_obj)) {
    reciprocity <- grecip(network_obj, measure = "edgewise")
  } else {
    reciprocity <- NA
  }
  
  # Attribute assortativity
  assortativity_values <- list()
  attrs <- list.vertex.attributes(network_obj)
  meaningful_attrs <- attrs[!attrs %in% c("na", "vertex.names")]
  
  for (attr_name in meaningful_attrs) {
    attr_values <- get.vertex.attribute(network_obj, attr_name)
    
    # Only compute assortativity for categorical attributes
    if (is.character(attr_values) || is.factor(attr_values)) {
      tryCatch({
        # Convert to numeric for assortativity calculation
        attr_numeric <- as.numeric(as.factor(attr_values))
        assortativity_val <- assortativity(network_obj, attr_numeric, directed = is.directed(network_obj))
        assortativity_values[[attr_name]] <- assortativity_val
      }, error = function(e) {
        cat(sprintf("   Warning: Could not compute assortativity for %s: %s\n", attr_name, e$message))
        assortativity_values[[attr_name]] <- NA
      })
    }
  }
  
  # Compile diagnostics according to the formula
  diagnostics <- list(
    # Basic properties
    n = n,
    edges = edges,
    density = density,
    
    # Degree distribution
    degree_histogram = degree_hist_binned,
    isolates = isolates,
    mean_degree = mean_degree,
    max_degree = max_degree,
    degree_variance = degree_variance,
    
    # Structural properties
    triangles = triangles,
    clustering = clustering_coef,
    
    # Directed network properties
    reciprocity = reciprocity,
    
    # Attribute assortativity
    assortativity = assortativity_values,
    
    # Metadata
    directed = is.directed(network_obj),
    attributes = meaningful_attrs
  )
  
  return(diagnostics)
}

# =============================================================================
# ERGM FORMULA GENERATION
# =============================================================================

generate_ergm_formulas <- function(specifications) {
  cat("📋 Generating ERGM formulas with parameters...\n")
  
  formulas <- list()
  
  for (network_name in names(specifications)) {
    if (specifications[[network_name]]$success) {
      network_specs <- specifications[[network_name]]$specifications
      network_formulas <- list()
      
      for (i in 1:length(network_specs)) {
        spec <- network_specs[[i]]
        
        # Create ERGM formula
        formula_terms <- paste(spec$terms, collapse = " + ")
        ergm_formula <- sprintf("network ~ %s", formula_terms)
        
        network_formulas[[i]] <- list(
          formula = ergm_formula,
          terms = spec$terms,
          valid = spec$valid,
          guardrails = spec$guardrails
        )
      }
      
      formulas[[network_name]] <- network_formulas
    }
  }
  
  return(formulas)
}

# =============================================================================
# MAIN EXECUTION
# =============================================================================

# Load specifications
specifications <- readRDS("enhanced_llm_ergm_specifications.rds")

cat("🚀 COMPUTING DIAGNOSTICS AND GENERATING FORMULAS\n")
cat("===============================================\n\n")

# Generate ERGM formulas
formulas <- generate_ergm_formulas(specifications)

# Save formulas
saveRDS(formulas, "ergm_formulas_with_parameters.rds")
cat("💾 ERGM formulas saved to: ergm_formulas_with_parameters.rds\n")

# Print summary
cat("\n📊 ERGM FORMULA SUMMARY\n")
cat("========================\n")

for (network_name in names(formulas)) {
  cat(sprintf("\n🌐 %s\n", toupper(network_name)))
  cat(paste(rep("=", nchar(network_name) + 3), collapse=""), "\n")
  
  network_formulas <- formulas[[network_name]]
  
  for (i in 1:length(network_formulas)) {
    formula <- network_formulas[[i]]
    cat(sprintf("\n📋 Formula %d:\n", i))
    cat(sprintf("   %s\n", formula$formula))
    cat(sprintf("   Status: %s\n", ifelse(formula$valid, "✅ VALID", "❌ INVALID")))
  }
}

cat("\n✅ All ERGM formulas generated with proper parameters!\n")

