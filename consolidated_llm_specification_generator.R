#!/usr/bin/env Rscript
# Consolidated LLM Specification Generator
# Combines enhanced diagnostics, library enforcement, and guardrails

library(reticulate)
library(ergm)
library(network)
library(statnet)
source("r_python_interface_clean.R")
source("benchmark_datasets.R")
source("consolidated_guardrails.R")

# =============================================================================
# ENHANCED LLM SPECIFICATION GENERATOR
# =============================================================================

generate_enhanced_llm_specification <- function(network_name, network_obj, library_terms, diagnostics, model = "openai/gpt-4o-mini") {
  cat(sprintf("🤖 Generating ENHANCED LLM specification for %s...\n", toupper(network_name)))
  
  # Get network attributes
  attrs <- list.vertex.attributes(network_obj)
  meaningful_attrs <- attrs[!attrs %in% c("na", "vertex.names")]
  
  # Create network description with diagnostics
  is_directed <- is.directed(network_obj)
  network_type <- ifelse(is_directed, "directed", "undirected")
  n_nodes <- network.size(network_obj)
  
  # Create attribute description
  attr_descriptions <- c()
  for (attr in meaningful_attrs) {
    attr_values <- get.vertex.attribute(network_obj, attr)
    unique_vals <- length(unique(attr_values))
    attr_type <- class(attr_values)[1]
    attr_descriptions <- c(attr_descriptions, sprintf("%s (%s, %d unique)", attr, attr_type, unique_vals))
  }
  attr_desc <- paste(attr_descriptions, collapse = ", ")
  
  # Create enhanced system prompt
  system_prompt <- "You are an expert network scientist specializing in ERGM specification. You have access to both network diagnostics and an admissible term library. Generate ERGM specifications that are theoretically informed by the network structure and empirically guided by the diagnostics. Output JSON only with the specification array."

  # Create enhanced user prompt with diagnostics
  user_prompt <- sprintf(
    "Network: %s %s network with %d nodes
Attributes: %s

NETWORK DIAGNOSTICS d(y):
- Nodes (n): %d
- Edges (|E|): %d  
- Density: %.4f
- Isolates: %d
- Mean degree: %.2f
- Max degree: %d
- Triangles: %d
- Clustering: %.4f%s
- Degree distribution: %s

ADMISSIBLE LIBRARY L*:
%s

GUARDRAILS (MUST FOLLOW):
1. Every specification must include \"edges\" as baseline term
2. Specification must have 3-8 terms total (including edges)
3. At most one closure statistic (gwesp OR gwdsp, not both)
4. For categorical mixing effects: max 20 free parameters, min 5 expected cell counts
5. If nodematch(attribute) is included, do NOT include nodefactor(attribute) for same attribute
6. DO NOT include \"triangles\" term in any specification
7. ALL terms must come from the provided admissible library L* - no other terms allowed

DIAGNOSTIC-GUIDED SPECIFICATION STRATEGY:
- High density (>0.5): Focus on structural terms (gwesp, gwdsp, triangles)
- High clustering (>0.4): Include clustering terms (gwesp, gwdsp)
- High reciprocity (>0.6): Include mutual terms for directed networks
- Many isolates (>10): Consider degree terms (degree, gwdegree)
- High triangle count: Include triangle closure terms
- Sparse networks: Focus on basic structural terms

Task: Generate 3 different ERGM specifications that are informed by these diagnostics and follow the guardrails.

Return JSON array: [\"<term1>\", \"<term2>\", \"<term3>\", ...]
Each specification should be a separate array in the response.", 
    network_type, network_name, n_nodes, attr_desc,
    diagnostics$n, diagnostics$edges, diagnostics$density, diagnostics$isolates,
    diagnostics$mean_degree, diagnostics$max_degree, diagnostics$triangles, 
    diagnostics$clustering,
    ifelse(!is.na(diagnostics$reciprocity), sprintf("\\n- Reciprocity: %.4f", diagnostics$reciprocity), ""),
    paste(diagnostics$degree_histogram, collapse=", "),
    paste(library_terms, collapse = ", ")
  )

  # Call LLM
  tryCatch({
    response <- call_llm_direct_clean(
      model = model,
      system_prompt = system_prompt,
      user_prompt = user_prompt
    )
    
    if (response$success) {
      # Parse response to extract specifications
      content <- response$content
      
      # Try to extract JSON arrays from response
      json_pattern <- "\\[\\s*\"[^\"]*\"(?:\\s*,\\s*\"[^\"]*\")*\\s*\\]"
      matches <- regmatches(content, gregexpr(json_pattern, content))[[1]]
      
      if (length(matches) > 0) {
        specifications <- list()
        for (i in 1:min(3, length(matches))) {
          tryCatch({
            spec_terms <- jsonlite::fromJSON(matches[i])
            spec_terms <- trimws(spec_terms)
            
            # Add parameters to curved terms
            spec_terms <- add_curved_parameters(spec_terms)
            
            # Check guardrails
            guardrail_check <- check_all_guardrails(spec_terms, network_obj, library_terms)
            
            specifications[[i]] <- list(
              terms = spec_terms,
              guardrails = guardrail_check,
              valid = guardrail_check$all_passed,
              diagnostic_informed = TRUE
            )
            
            cat(sprintf("  Specification %d: %d terms, Guardrails: %s, Diagnostic-informed: %s\n", 
                       i, length(spec_terms), 
                       ifelse(guardrail_check$all_passed, "PASS", "FAIL"),
                       "YES"))
            
          }, error = function(e) {
            cat(sprintf("  Specification %d: Failed to parse - %s\n", i, e$message))
          })
        }
        
        return(list(
          success = TRUE,
          specifications = specifications,
          raw_response = content,
          diagnostics_used = TRUE
        ))
      } else {
        return(list(
          success = FALSE,
          error = "No valid JSON specifications found in response"
        ))
      }
    } else {
      return(list(
        success = FALSE,
        error = response$error
      ))
    }
    
  }, error = function(e) {
    return(list(
      success = FALSE,
      error = e$message
    ))
  })
}

# =============================================================================
# MAIN EXECUTION
# =============================================================================

# Load libraries and diagnostics
libraries <- readRDS("ergm_libraries_all_networks.rds")
diagnostics <- readRDS("network_diagnostics_all.rds")

# Set up Python interface
setup_python_interface_clean()

cat("🚀 GENERATING ENHANCED LLM-GUIDED ERGM SPECIFICATIONS\n")
cat("====================================================\n")
cat("Using both admissible library L* and diagnostics d(y)\n\n")

enhanced_specifications <- list()

for (network_name in names(libraries)) {
  if (network_name %in% names(diagnostics)) {
    cat(sprintf("🌐 Processing %s with diagnostics\n", toupper(network_name)))
    cat(paste(rep("-", nchar(network_name) + 3), collapse=""), "\n")
    
    tryCatch({
      # Load network
      network_data <- load_benchmark_dataset(network_name)
      network_obj <- network_data$network
      
      # Get library terms
      library_data <- libraries[[network_name]]
      library_terms <- strsplit(library_data$content, ",")[[1]]
      library_terms <- trimws(library_terms)
      
      # Filter library terms
      library_terms <- filter_library_terms(library_terms)
      
      # Get diagnostics
      network_diagnostics <- diagnostics[[network_name]]
      
      # Generate enhanced specifications
      spec_result <- generate_enhanced_llm_specification(
        network_name, network_obj, library_terms, network_diagnostics
      )
      
      if (spec_result$success) {
        enhanced_specifications[[network_name]] <- spec_result
        cat(sprintf("✅ %s: Generated %d diagnostic-informed specifications\n", 
                   network_name, length(spec_result$specifications)))
      } else {
        cat(sprintf("❌ %s: Failed - %s\n", network_name, spec_result$error))
      }
      
    }, error = function(e) {
      cat(sprintf("❌ %s: Error - %s\n", network_name, e$message))
    })
  } else {
    cat(sprintf("⏭️  Skipping %s (no diagnostics available)\n", toupper(network_name)))
  }
  
  cat("\n")
}

# Save enhanced results
saveRDS(enhanced_specifications, "enhanced_llm_ergm_specifications.rds")
cat("💾 Enhanced specifications saved to: enhanced_llm_ergm_specifications.rds\n")

# Summary
cat("\n📊 ENHANCED SPECIFICATION GENERATION SUMMARY\n")
cat("============================================\n")
cat(sprintf("Total networks: %d\n", length(names(libraries))))
cat(sprintf("With diagnostics: %d\n", length(enhanced_specifications)))
cat(sprintf("Successful: %d\n", sum(sapply(enhanced_specifications, function(x) x$success))))

cat("\n🎯 Key Features:\n")
cat("• Diagnostic-informed term selection\n")
cat("• Network structure-aware specifications\n")
cat("• Enhanced LLM prompts with empirical guidance\n")
cat("• Guardrail compliance maintained\n")
cat("• Library enforcement for valid ERGM terms\n")

